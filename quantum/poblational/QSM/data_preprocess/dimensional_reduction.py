"""
dimensional_reduction.py

Script unificado (preprocesado + quantum-ready + row_reduction + trazabilidad de filas).

Incluye:
1) Clase QMLPreprocessor para:
   - Cargar datos y añadir trazabilidad (columna '__original_index__')
   - Binning configurable del target (edges/labels o bins_dict)
   - Split temporal (preferido) o aleatorio
   - Preprocesado numérico
   - Transformación quantum-ready (bloques + PCA + SelectKBest + MinMax(-1,1))
   - Row reduction configurable por bin (cuotas exactas por clase/bin o proporcional)
   - Getters para rastrear a qué fila del dataset original corresponde cada fila del train/test final
   - Baselines opcionales
   - Guardado de artifacts incluyendo índices originales usados

2) Utilidades:
   - evaluate_subtrain_sizes: evalúa tamaños de subtrain (tipo lo que tenías en row_reduction.py)

Notas:
- Importar este módulo NO ejecuta nada.
- Ejecutarlo como script SÍ ejecuta main().

Basado en tus scripts anteriores :contentReference[oaicite:0]{index=0} y :contentReference[oaicite:1]{index=1} (reescrito y extendido).
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import List, Optional, Tuple, Dict, Any, Sequence, Union

import numpy as np
import pandas as pd

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler, MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, mutual_info_classif
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, f1_score

from sklearn.ensemble import HistGradientBoostingClassifier


# =============================================================================
# Config por defecto
# =============================================================================
DEFAULT_DATA_PATH = "train_USA_df_boosting.csv"

TARGET_COL = "weekly_county_tot_hri_agg"
DATE_COL = "week"
COUNTY_ID_COL = "county_fips"

# Columna interna para trazabilidad
ORIG_INDEX_COL = "__original_index__"

# Binning por defecto: 3 bins 0 / 1-2 / >=3
DEFAULT_BINS_EDGES = [-0.5, 0.5, 2.5, np.inf]
DEFAULT_BINS_LABELS = [0, 1, 2]

# Dimensión final quantum-ready
DEFAULT_N_QUBITS_TARGET = 8

# PCA por bloque
DEFAULT_PCA_ACS_COMPONENTS = 3
DEFAULT_PCA_EMP_COMPONENTS = 2
DEFAULT_PCA_HW_COMPONENTS = 3


# =============================================================================
# Utilities
# =============================================================================
def bin_target(y: pd.Series, bins_edges: Sequence[float], bins_labels: Sequence[int]) -> pd.Series:
    """Binning del target con edges/labels configurables."""
    return pd.cut(y, bins=list(bins_edges), labels=list(bins_labels)).astype(int)


def temporal_split(
    df: pd.DataFrame,
    date_col: str,
    test_size: float = 0.2
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Split por tiempo: earliest -> train, latest -> test.
    OJO: NO resetea índice, para no romper trazabilidad. (Aun así, tenemos ORIG_INDEX_COL.)
    """
    df_sorted = df.sort_values(date_col)
    n = len(df_sorted)
    cut = int(np.floor((1 - test_size) * n))
    train_df = df_sorted.iloc[:cut].copy()
    test_df = df_sorted.iloc[cut:].copy()
    return train_df, test_df


def select_numeric_df(df: pd.DataFrame, keep_cols: Optional[List[str]] = None) -> pd.DataFrame:
    """Devuelve solo columnas numéricas (y copia). Si keep_cols se da, mantiene ese orden/subconjunto."""
    if keep_cols is not None:
        out = df[keep_cols].copy()
        return out
    numeric_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    return df[numeric_cols].copy()


@dataclass
class FeatureBlocks:
    climate: List[str]
    heatwave: List[str]
    temporal: List[str]
    employment: List[str]
    acs: List[str]
    drop: List[str]


def infer_feature_blocks(df: pd.DataFrame, target_col: str, date_col: str, county_id_col: str) -> FeatureBlocks:
    """
    Infere bloques desde nombres de columnas (robusto a variaciones).
    """
    cols = set(df.columns)

    climate_candidates = ["tmax", "tmean", "tmin", "rh", "prcp", "srad"]
    climate = [c for c in climate_candidates if c in cols]

    heatwave = []
    for c in df.columns:
        lc = c.lower()
        if (
            "hw_kernel" in lc
            or "is_heat_wave" in lc
            or ("heat" in lc and "weekly" not in lc and c != target_col)
            or "rel_thr_90" in lc
            or "rel_thr_95" in lc
        ):
            if c != target_col:
                heatwave.append(c)

    temporal = []
    if "season_gaussian" in cols:
        temporal.append("season_gaussian")
    if "week_of_year" in cols:
        temporal.append("week_of_year")

    emp_candidates = ["services", "construction", "industry", "agriculture"]
    employment = [c for c in emp_candidates if c in cols]

    acs = [c for c in df.columns if c.startswith("DP05_")]

    drop = [target_col]
    if date_col in cols:
        drop.append(date_col)
    if county_id_col in cols:
        drop.append(county_id_col)

    def uniq_keep_order(items: List[str]) -> List[str]:
        seen = set()
        out = []
        for it in items:
            if it not in seen:
                seen.add(it)
                out.append(it)
        return out

    climate = uniq_keep_order(climate)
    heatwave = uniq_keep_order([c for c in heatwave if c not in climate])
    temporal = uniq_keep_order([c for c in temporal if c not in climate and c not in heatwave])
    employment = uniq_keep_order([c for c in employment if c not in climate and c not in heatwave and c not in temporal])
    acs = uniq_keep_order([c for c in acs if c not in climate and c not in heatwave and c not in temporal and c not in employment])

    return FeatureBlocks(
        climate=climate,
        heatwave=heatwave,
        temporal=temporal,
        employment=employment,
        acs=acs,
        drop=drop
    )


# =============================================================================
# Transformers
# =============================================================================
class BlockwisePCA(BaseEstimator, TransformerMixin):
    """Escala + PCA para un subset de columnas."""
    def __init__(self, columns: List[str], n_components: int, scaler=None, pca_random_state: int = 0):
        self.columns = columns
        self.n_components = n_components
        self.scaler = scaler if scaler is not None else RobustScaler()
        self.pca_random_state = pca_random_state
        self._pipe: Optional[Pipeline] = None

    def fit(self, X: pd.DataFrame, y=None):
        if len(self.columns) == 0:
            self._pipe = None
            return self
        self._pipe = Pipeline([
            ("scaler", self.scaler),
            ("pca", PCA(n_components=min(self.n_components, len(self.columns)), random_state=self.pca_random_state)),
        ])
        self._pipe.fit(X[self.columns].astype(float))
        return self

    def transform(self, X: pd.DataFrame) -> np.ndarray:
        if len(self.columns) == 0:
            return np.zeros((len(X), 0), dtype=float)
        if self._pipe is None:
            raise RuntimeError("BlockwisePCA no está fitteado.")
        return self._pipe.transform(X[self.columns].astype(float))


class PassThroughNumeric(BaseEstimator, TransformerMixin):
    """Escala columnas numéricas y las pasa (sin PCA)."""
    def __init__(self, columns: List[str], scaler=None):
        self.columns = columns
        self.scaler = scaler if scaler is not None else RobustScaler()
        self._scaler: Optional[RobustScaler] = None

    def fit(self, X: pd.DataFrame, y=None):
        if len(self.columns) == 0:
            self._scaler = None
            return self
        self._scaler = self.scaler
        self._scaler.fit(X[self.columns].astype(float))
        return self

    def transform(self, X: pd.DataFrame) -> np.ndarray:
        if len(self.columns) == 0:
            return np.zeros((len(X), 0), dtype=float)
        if self._scaler is None:
            raise RuntimeError("PassThroughNumeric no está fitteado.")
        return self._scaler.transform(X[self.columns].astype(float))


class QuantumReadyTransformer(BaseEstimator, TransformerMixin):
    """
    Pipeline quantum-ready:
    - Escala climate + temporal (robust)
    - PCA por bloques heatwave/employment/acs
    - Concat
    - SelectKBest supervisado (mutual_info_classif) hasta n_qubits_target
    - MinMaxScaler a (-1, 1)
    """
    def __init__(
        self,
        blocks: FeatureBlocks,
        pca_acs_components: int = DEFAULT_PCA_ACS_COMPONENTS,
        pca_emp_components: int = DEFAULT_PCA_EMP_COMPONENTS,
        pca_hw_components: int = DEFAULT_PCA_HW_COMPONENTS,
        n_qubits_target: int = DEFAULT_N_QUBITS_TARGET,
        random_state: int = 0
    ):
        self.blocks = blocks
        self.pca_acs_components = pca_acs_components
        self.pca_emp_components = pca_emp_components
        self.pca_hw_components = pca_hw_components
        self.n_qubits_target = n_qubits_target
        self.random_state = random_state

        self._climate: Optional[PassThroughNumeric] = None
        self._temporal: Optional[PassThroughNumeric] = None
        self._hw: Optional[BlockwisePCA] = None
        self._emp: Optional[BlockwisePCA] = None
        self._acs: Optional[BlockwisePCA] = None

        self._selector: Optional[SelectKBest] = None
        self._to_minus1_1: Optional[MinMaxScaler] = None

    def fit(self, X: pd.DataFrame, y=None):
        if y is None:
            raise ValueError("QuantumReadyTransformer.fit necesita y (target) para selección supervisada.")

        self._climate = PassThroughNumeric(self.blocks.climate).fit(X, y)
        self._temporal = PassThroughNumeric(self.blocks.temporal).fit(X, y)
        self._hw = BlockwisePCA(self.blocks.heatwave, self.pca_hw_components, pca_random_state=self.random_state).fit(X, y)
        self._emp = BlockwisePCA(self.blocks.employment, self.pca_emp_components, pca_random_state=self.random_state).fit(X, y)
        self._acs = BlockwisePCA(self.blocks.acs, self.pca_acs_components, pca_random_state=self.random_state).fit(X, y)

        Z = self._concat_blocks(X)
        k = min(self.n_qubits_target, Z.shape[1]) if Z.shape[1] > 0 else 0

        self._selector = SelectKBest(score_func=mutual_info_classif, k=k)
        self._selector.fit(Z, y)

        Zs = self._selector.transform(Z)

        self._to_minus1_1 = MinMaxScaler(feature_range=(-1, 1))
        self._to_minus1_1.fit(Zs)
        return self

    def _concat_blocks(self, X: pd.DataFrame) -> np.ndarray:
        if any(t is None for t in [self._climate, self._temporal, self._hw, self._emp, self._acs]):
            raise RuntimeError("QuantumReadyTransformer no está fitteado.")
        parts = [
            self._climate.transform(X),
            self._temporal.transform(X),
            self._hw.transform(X),
            self._emp.transform(X),
            self._acs.transform(X),
        ]
        return np.concatenate(parts, axis=1)

    def transform(self, X: pd.DataFrame) -> np.ndarray:
        if self._selector is None or self._to_minus1_1 is None:
            raise RuntimeError("QuantumReadyTransformer no está fitteado.")
        Z = self._concat_blocks(X)
        Zs = self._selector.transform(Z)
        Zq = self._to_minus1_1.transform(Zs)
        return Zq


# =============================================================================
# Row reduction (cuotas por bin) + evaluación de tamaños
# =============================================================================
def stratified_sample_indices_fixed_counts(
    y: np.ndarray,
    counts_per_class: Dict[int, int],
    random_state: int = 0,
    allow_smaller_if_not_enough: bool = True
) -> np.ndarray:
    """
    Devuelve índices (en el eje 0 de y) muestreados con cuotas EXACTAS por clase.

    counts_per_class: {clase: n_deseado}
    - Si una clase no está en y, se ignora.
    - Si n_deseado > disponible:
        - si allow_smaller_if_not_enough=True: toma todos los disponibles
        - si False: lanza error
    """
    rng = np.random.default_rng(random_state)
    y = np.asarray(y)

    chosen_all: List[np.ndarray] = []
    classes_present = np.unique(y)

    for cls, n_desired in counts_per_class.items():
        if cls not in classes_present:
            continue
        cls_idx = np.where(y == cls)[0]
        n_avail = len(cls_idx)

        if n_desired <= 0:
            continue

        if n_desired > n_avail:
            if not allow_smaller_if_not_enough:
                raise ValueError(f"Clase {cls}: pides {n_desired} pero solo hay {n_avail}.")
            n_take = n_avail
        else:
            n_take = n_desired

        chosen = rng.choice(cls_idx, size=n_take, replace=False)
        chosen_all.append(chosen)

    if len(chosen_all) == 0:
        return np.array([], dtype=int)

    idxs = np.concatenate(chosen_all)
    rng.shuffle(idxs)
    return idxs


def stratified_sample_indices_total_n(
    y: np.ndarray,
    n_total: int,
    random_state: int = 0
) -> np.ndarray:
    """
    Muestreo estratificado "aprox" como tu estrategia: asigna cuotas proporcionales por clase.
    Garantiza >=1 por clase presente (si n_total permite), y recorta si alguna clase no tiene suficientes.
    """
    rng = np.random.default_rng(random_state)
    y = np.asarray(y)

    classes = np.unique(y)
    idxs_list: List[np.ndarray] = []

    if n_total <= 0:
        return np.array([], dtype=int)

    # cuotas proporcionales
    for cls in classes:
        cls_idx = np.where(y == cls)[0]
        take = int(round(n_total * (len(cls_idx) / len(y))))
        take = max(take, 1)
        take = min(take, len(cls_idx))
        chosen = rng.choice(cls_idx, size=take, replace=False)
        idxs_list.append(chosen)

    idxs = np.concatenate(idxs_list)
    rng.shuffle(idxs)

    # Si por redondeos nos pasamos mucho de n_total, recortamos
    if len(idxs) > n_total:
        idxs = idxs[:n_total]
    return idxs


def evaluate_subtrain_sizes(
    X_train: np.ndarray,
    y_train: Union[np.ndarray, Sequence[int]],
    X_test: np.ndarray,
    y_test: Union[np.ndarray, Sequence[int]],
    sizes: Sequence[int] = (500, 1000, 1500, 2000, 3000, 4000),
    random_state: int = 123
) -> List[Tuple[int, float]]:
    """
    Evalúa macro-F1 para distintos tamaños de subtrain usando muestreo estratificado proporcional.
    (Equivalente a tu row_reduction.py :contentReference[oaicite:2]{index=2} pero integrado.)
    """
    rng = np.random.default_rng(random_state)
    y_train = np.asarray(y_train)
    y_test = np.asarray(y_test)

    results: List[Tuple[int, float]] = []
    for n in sizes:
        # muestreo estratificado simple (aprox) con cuotas proporcionales
        idxs = []
        for cls in np.unique(y_train):
            cls_idx = np.where(y_train == cls)[0]
            take = int(round(n * (len(cls_idx) / len(y_train))))
            take = max(take, 1)
            take = min(take, len(cls_idx))
            chosen = rng.choice(cls_idx, size=take, replace=False)
            idxs.append(chosen)

        idxs = np.concatenate(idxs)
        rng.shuffle(idxs)

        X_sub = X_train[idxs]
        y_sub = y_train[idxs]

        clf = HistGradientBoostingClassifier(
            max_depth=6,
            learning_rate=0.08,
            max_iter=400,
            random_state=0
        )
        clf.fit(X_sub, y_sub)
        pred = clf.predict(X_test)

        macro_f1 = f1_score(y_test, pred, average="macro")
        results.append((len(y_sub), float(macro_f1)))

        print(f"N={len(y_sub):4d}  macro-F1={macro_f1:.4f}")

    return results


# =============================================================================
# Clase principal: QMLPreprocessor (con trazabilidad + row_reduction configurable)
# =============================================================================
class QMLPreprocessor:
    """
    Pipeline completo con:
    - Trazabilidad con ORIG_INDEX_COL
    - Binning configurable
    - Split temporal/aleatorio
    - Quantum-ready transform
    - Row reduction configurable por bin/clase (en TRAIN)
    """

    def __init__(
        self,
        data_path: str = DEFAULT_DATA_PATH,
        target_col: str = TARGET_COL,
        date_col: str = DATE_COL,
        county_id_col: str = COUNTY_ID_COL,

        # split
        test_size: float = 0.2,
        random_state: int = 0,

        # binning
        bins_edges: Sequence[float] = DEFAULT_BINS_EDGES,
        bins_labels: Sequence[int] = DEFAULT_BINS_LABELS,

        # quantum-ready
        n_qubits_target: int = DEFAULT_N_QUBITS_TARGET,
        pca_acs_components: int = DEFAULT_PCA_ACS_COMPONENTS,
        pca_emp_components: int = DEFAULT_PCA_EMP_COMPONENTS,
        pca_hw_components: int = DEFAULT_PCA_HW_COMPONENTS,

        # row reduction
        # - Si counts_per_bin no es None: aplica cuotas exactas por clase/bin en TRAIN
        # - Si counts_per_bin es None y subtrain_total_n no es None: muestreo estratificado proporcional a n_total en TRAIN
        counts_per_bin: Optional[Dict[int, int]] = None,
        subtrain_total_n: Optional[int] = None,
        allow_smaller_if_not_enough: bool = True,
    ):
        self.data_path = data_path
        self.target_col = target_col
        self.date_col = date_col
        self.county_id_col = county_id_col

        self.test_size = test_size
        self.random_state = random_state

        self.bins_edges = list(bins_edges)
        self.bins_labels = list(bins_labels)

        self.n_qubits_target = n_qubits_target
        self.pca_acs_components = pca_acs_components
        self.pca_emp_components = pca_emp_components
        self.pca_hw_components = pca_hw_components

        self.counts_per_bin = counts_per_bin
        self.subtrain_total_n = subtrain_total_n
        self.allow_smaller_if_not_enough = allow_smaller_if_not_enough

        # Estado / outputs
        self.df_original: Optional[pd.DataFrame] = None

        # Bloques / transform
        self.blocks: Optional[FeatureBlocks] = None
        self.transformer: Optional[QuantumReadyTransformer] = None

        # Dataframes de features (antes y después)
        self.df_numeric_features_all: Optional[pd.DataFrame] = None
        self.df_quantum_ready_all: Optional[pd.DataFrame] = None

        # Split (antes de row reduction)
        self.train_df: Optional[pd.DataFrame] = None
        self.test_df: Optional[pd.DataFrame] = None

        self.X_train_num: Optional[pd.DataFrame] = None
        self.X_test_num: Optional[pd.DataFrame] = None
        self.y_train: Optional[pd.Series] = None
        self.y_test: Optional[pd.Series] = None

        # Índices originales (por fila) para train/test antes de reducción
        self.train_original_indices: Optional[np.ndarray] = None
        self.test_original_indices: Optional[np.ndarray] = None

        # Quantum-ready arrays (antes de reducción)
        self.X_train_q: Optional[np.ndarray] = None
        self.X_test_q: Optional[np.ndarray] = None

        # Row reduction (final train)
        self.reduced_train_mask_indices: Optional[np.ndarray] = None  # índices en el eje 0 del train (antes de reducción)
        self.X_train_q_reduced: Optional[np.ndarray] = None
        self.y_train_reduced: Optional[np.ndarray] = None
        self.train_original_indices_reduced: Optional[np.ndarray] = None

    # -------------------------
    # Load
    # -------------------------
    def load_data(self) -> pd.DataFrame:
        df = pd.read_csv(self.data_path)

        # trazabilidad: guardamos índice original como columna explícita
        df[ORIG_INDEX_COL] = df.index.astype(int)

        if self.date_col in df.columns:
            df[self.date_col] = pd.to_datetime(df[self.date_col], errors="coerce")

        self.df_original = df.copy()
        return df

    # -------------------------
    # Pipeline principal
    # -------------------------
    def preprocess(self) -> "QMLPreprocessor":
        df = self.load_data()
        if self.target_col not in df.columns:
            raise ValueError(f"No encuentro la columna target '{self.target_col}' en el dataset.")

        # 1) y binning
        y_bin = bin_target(df[self.target_col], self.bins_edges, self.bins_labels)

        # 2) infer blocks
        blocks = infer_feature_blocks(df, self.target_col, self.date_col, self.county_id_col)

        # 3) construir X: quitamos drop + preservamos ORIG_INDEX_COL para mapping
        drop_cols = [c for c in blocks.drop if c in df.columns]
        X_all_raw = df.drop(columns=drop_cols, errors="ignore").copy()

        # Nota: mantenemos ORIG_INDEX_COL aparte; no debe entrar como feature
        if ORIG_INDEX_COL in X_all_raw.columns:
            # lo sacamos de features y lo guardamos para mapear
            pass

        # 4) numeric-only features (sin ORIG_INDEX_COL)
        X_all_features = X_all_raw.drop(columns=[ORIG_INDEX_COL], errors="ignore")
        X_all_num = select_numeric_df(X_all_features)
        self.df_numeric_features_all = X_all_num.copy()

        # 5) actualizar blocks al subset numérico real
        blocks = FeatureBlocks(
            climate=[c for c in blocks.climate if c in X_all_num.columns],
            heatwave=[c for c in blocks.heatwave if c in X_all_num.columns],
            temporal=[c for c in blocks.temporal if c in X_all_num.columns],
            employment=[c for c in blocks.employment if c in X_all_num.columns],
            acs=[c for c in blocks.acs if c in X_all_num.columns],
            drop=[],
        )
        self.blocks = blocks

        # 6) split
        df_join = df.join(y_bin.rename("y_bin"))
        if self.date_col in df_join.columns and df_join[self.date_col].notna().any():
            train_df, test_df = temporal_split(df_join, date_col=self.date_col, test_size=self.test_size)
        else:
            train_df, test_df = train_test_split(
                df_join,
                test_size=self.test_size,
                random_state=self.random_state,
                stratify=df_join["y_bin"].astype(int)
            )

        self.train_df = train_df.copy()
        self.test_df = test_df.copy()

        # 7) y y X numéricas para train/test + trazabilidad de filas
        self.y_train = train_df["y_bin"].astype(int)
        self.y_test = test_df["y_bin"].astype(int)

        self.train_original_indices = train_df[ORIG_INDEX_COL].to_numpy(dtype=int)
        self.test_original_indices = test_df[ORIG_INDEX_COL].to_numpy(dtype=int)

        # Asegurar mismas columnas y orden que X_all_num
        # (Usamos X_all_num.columns como "schema" definitivo)
        self.X_train_num = select_numeric_df(train_df[X_all_num.columns].copy(), keep_cols=list(X_all_num.columns))
        self.X_test_num = select_numeric_df(test_df[X_all_num.columns].copy(), keep_cols=list(X_all_num.columns))

        # 8) transformer quantum-ready
        self.transformer = QuantumReadyTransformer(
            blocks=self.blocks,
            pca_acs_components=self.pca_acs_components,
            pca_emp_components=self.pca_emp_components,
            pca_hw_components=self.pca_hw_components,
            n_qubits_target=self.n_qubits_target,
            random_state=self.random_state,
        )

        self.X_train_q = self.transformer.fit_transform(self.X_train_num, self.y_train)
        self.X_test_q = self.transformer.transform(self.X_test_num)

        # DF quantum-ready para TODO el dataset
        X_all_q = self.transformer.transform(X_all_num)
        self.df_quantum_ready_all = pd.DataFrame(
            X_all_q,
            columns=[f"q_feat_{i}" for i in range(X_all_q.shape[1])]
        )

        # 9) row reduction (solo TRAIN)
        self._apply_row_reduction_train()

        return self

    def _apply_row_reduction_train(self) -> None:
        if self.X_train_q is None or self.y_train is None or self.train_original_indices is None:
            raise RuntimeError("Primero ejecuta preprocess() completo antes de row reduction.")

        y_train_np = np.asarray(self.y_train, dtype=int)

        if self.counts_per_bin is not None:
            idxs = stratified_sample_indices_fixed_counts(
                y=y_train_np,
                counts_per_class=self.counts_per_bin,
                random_state=self.random_state,
                allow_smaller_if_not_enough=self.allow_smaller_if_not_enough
            )
        elif self.subtrain_total_n is not None:
            idxs = stratified_sample_indices_total_n(
                y=y_train_np,
                n_total=int(self.subtrain_total_n),
                random_state=self.random_state
            )
        else:
            # no reduction
            idxs = np.arange(len(y_train_np), dtype=int)

        self.reduced_train_mask_indices = idxs
        self.X_train_q_reduced = self.X_train_q[idxs]
        self.y_train_reduced = y_train_np[idxs]
        self.train_original_indices_reduced = self.train_original_indices[idxs]

    # -------------------------
    # Getters clave
    # -------------------------
    def get_original_df(self) -> pd.DataFrame:
        if self.df_original is None:
            raise RuntimeError("Primero llama a preprocess() o load_data().")
        return self.df_original

    def get_numeric_features_df(self) -> pd.DataFrame:
        if self.df_numeric_features_all is None:
            raise RuntimeError("Primero llama a preprocess().")
        return self.df_numeric_features_all

    def get_quantum_ready_df(self) -> pd.DataFrame:
        if self.df_quantum_ready_all is None:
            raise RuntimeError("Primero llama a preprocess().")
        return self.df_quantum_ready_all

    # --- mapping de filas ---
    def get_train_original_indices(self, reduced: bool = True) -> np.ndarray:
        """
        Devuelve los índices del dataset original correspondientes a las filas de TRAIN.
        reduced=True -> los del train final (tras row reduction)
        reduced=False -> los del train completo (antes de reducción)
        """
        if reduced:
            if self.train_original_indices_reduced is None:
                raise RuntimeError("Primero llama a preprocess().")
            return self.train_original_indices_reduced
        else:
            if self.train_original_indices is None:
                raise RuntimeError("Primero llama a preprocess().")
            return self.train_original_indices

    def get_test_original_indices(self) -> np.ndarray:
        """Índices del dataset original correspondientes a TEST (no se reduce)."""
        if self.test_original_indices is None:
            raise RuntimeError("Primero llama a preprocess().")
        return self.test_original_indices

    def get_train_test_quantum(
        self,
        reduced_train: bool = True
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Devuelve X_train_q, X_test_q, y_train, y_test.
        Por defecto devuelve TRAIN reducido (lo que finalmente entrenas).
        """
        if self.X_test_q is None or self.y_test is None:
            raise RuntimeError("Primero llama a preprocess().")

        if reduced_train:
            if self.X_train_q_reduced is None or self.y_train_reduced is None:
                raise RuntimeError("Primero llama a preprocess().")
            return (
                self.X_train_q_reduced,
                self.X_test_q,
                np.asarray(self.y_train_reduced, dtype=np.int64),
                np.asarray(self.y_test, dtype=np.int64),
            )
        else:
            if self.X_train_q is None or self.y_train is None:
                raise RuntimeError("Primero llama a preprocess().")
            return (
                self.X_train_q,
                self.X_test_q,
                np.asarray(self.y_train, dtype=np.int64),
                np.asarray(self.y_test, dtype=np.int64),
            )

    # -------------------------
    # Baselines opcionales
    # -------------------------
    def run_baseline_checks(self, use_reduced_train: bool = True) -> Dict[str, Any]:
        """
        Baseline clásico:
        - árbol en raw (scaled robust)
        - árbol en quantum-ready (train reducido o completo)
        """
        if any(v is None for v in [self.X_train_num, self.X_test_num, self.y_train, self.y_test, self.X_train_q, self.X_test_q]):
            raise RuntimeError("Primero llama a preprocess().")

        # A) árbol en raw scaled (NO aplica row reduction por defecto, pero puedes si quieres)
        raw_scaler = RobustScaler()
        X_train_raw = raw_scaler.fit_transform(self.X_train_num)
        X_test_raw = raw_scaler.transform(self.X_test_num)

        if use_reduced_train and self.reduced_train_mask_indices is not None:
            idxs = self.reduced_train_mask_indices
            X_train_raw_used = X_train_raw[idxs]
            y_train_used = np.asarray(self.y_train, dtype=int)[idxs]
        else:
            X_train_raw_used = X_train_raw
            y_train_used = np.asarray(self.y_train, dtype=int)

        baseline_tree = HistGradientBoostingClassifier(
            max_depth=6,
            learning_rate=0.08,
            max_iter=400,
            random_state=self.random_state
        )
        baseline_tree.fit(X_train_raw_used, y_train_used)
        pred_raw = baseline_tree.predict(X_test_raw)

        report_raw = classification_report(self.y_test, pred_raw, digits=3, zero_division=0)
        cm_raw = confusion_matrix(self.y_test, pred_raw)

        # B) árbol en quantum-ready
        if use_reduced_train:
            if self.X_train_q_reduced is None or self.y_train_reduced is None:
                raise RuntimeError("No hay train reducido. Revisa row reduction.")
            X_train_q_used = self.X_train_q_reduced
            y_train_q_used = self.y_train_reduced
        else:
            X_train_q_used = self.X_train_q
            y_train_q_used = np.asarray(self.y_train, dtype=int)

        tree_on_q = HistGradientBoostingClassifier(
            max_depth=6,
            learning_rate=0.08,
            max_iter=400,
            random_state=self.random_state
        )
        tree_on_q.fit(X_train_q_used, y_train_q_used)
        pred_q = tree_on_q.predict(self.X_test_q)

        report_q = classification_report(self.y_test, pred_q, digits=3, zero_division=0)
        cm_q = confusion_matrix(self.y_test, pred_q)

        q_range = (float(X_train_q_used.min()), float(X_train_q_used.max())) if X_train_q_used.size else (None, None)

        return {
            "report_raw": report_raw,
            "confusion_raw": cm_raw,
            "report_q": report_q,
            "confusion_q": cm_q,
            "quantum_shape_train_used": X_train_q_used.shape,
            "quantum_range_train_used": q_range,
            "train_used_size": int(len(y_train_q_used)),
        }

    # -------------------------
    # Guardado de artifacts con trazabilidad
    # -------------------------
    def save_artifacts(self, outdir: str = "artifacts_qml") -> str:
        """
        Guarda:
        - npz con X_train_q_reduced (por defecto lo que entrenas), X_test_q, y_train_reduced, y_test
        - arrays de original_index para train/test (para poder mapear predicciones)
        - transformer joblib
        """
        if any(v is None for v in [self.transformer, self.X_test_q, self.y_test, self.X_train_q_reduced, self.y_train_reduced]):
            raise RuntimeError("Primero llama a preprocess() y asegúrate de tener train reducido.")

        os.makedirs(outdir, exist_ok=True)

        np.savez_compressed(
            os.path.join(outdir, "qml_ready_data.npz"),
            X_train_q=self.X_train_q_reduced.astype(np.float32),
            X_test_q=self.X_test_q.astype(np.float32),
            y_train=np.asarray(self.y_train_reduced, dtype=np.int64),
            y_test=np.asarray(self.y_test, dtype=np.int64),
            train_original_index=np.asarray(self.get_train_original_indices(reduced=True), dtype=np.int64),
            test_original_index=np.asarray(self.get_test_original_indices(), dtype=np.int64),
        )

        import joblib
        joblib.dump(self.transformer, os.path.join(outdir, "qml_transformer.joblib"))

        # También guardamos configuración básica (útil para reproducir)
        cfg = {
            "data_path": self.data_path,
            "target_col": self.target_col,
            "date_col": self.date_col,
            "county_id_col": self.county_id_col,
            "test_size": self.test_size,
            "random_state": self.random_state,
            "bins_edges": self.bins_edges,
            "bins_labels": self.bins_labels,
            "n_qubits_target": self.n_qubits_target,
            "pca_acs_components": self.pca_acs_components,
            "pca_emp_components": self.pca_emp_components,
            "pca_hw_components": self.pca_hw_components,
            "counts_per_bin": self.counts_per_bin,
            "subtrain_total_n": self.subtrain_total_n,
            "allow_smaller_if_not_enough": self.allow_smaller_if_not_enough,
        }
        pd.Series(cfg).to_json(os.path.join(outdir, "config.json"), indent=2)

        return outdir


# =============================================================================
# Main (ejecución directa opcional)
# =============================================================================
def main():
    """
    Ejemplo de ejecución como script.

    Ajusta aquí:
    - counts_per_bin para cuotas exactas por bin (lo que pediste)
    - o subtrain_total_n para reducción proporcional
    """
    # Ejemplo: quiero exactamente N por bin/clase en TRAIN (si no hay suficiente, toma lo que haya)
    counts_per_bin = {0: 800, 1: 800, 2: 800}  # <- CONFIGURA AQUÍ

    prep = QMLPreprocessor(
        data_path=DEFAULT_DATA_PATH,
        counts_per_bin=counts_per_bin,   # cuotas exactas
        # subtrain_total_n=2500,          # alternativa proporcional (si counts_per_bin=None)
        n_qubits_target=DEFAULT_N_QUBITS_TARGET,
        random_state=0,
        test_size=0.2,
    ).preprocess()

    print("\n--- OK: Preprocesado completado ---")
    print("Original shape:", prep.get_original_df().shape)
    print("Numeric features shape:", prep.get_numeric_features_df().shape)
    print("Quantum-ready (all) shape:", prep.get_quantum_ready_df().shape)

    X_train_q, X_test_q, y_train, y_test = prep.get_train_test_quantum(reduced_train=True)
    print("\nTrain (reduced) quantum shape:", X_train_q.shape)
    print("Test quantum shape:", X_test_q.shape)
    print("Train class distribution (reduced):", dict(pd.Series(y_train).value_counts().sort_index()))
    print("Test class distribution:", dict(pd.Series(y_test).value_counts().sort_index()))

    # Trazabilidad demo
    train_orig = prep.get_train_original_indices(reduced=True)
    test_orig = prep.get_test_original_indices()
    print("\nEjemplo mapping:")
    print("  train reduced original_index (primeros 10):", train_orig[:10].tolist())
    print("  test original_index (primeros 10):", test_orig[:10].tolist())

    # Baselines
    metrics = prep.run_baseline_checks(use_reduced_train=True)
    print("\n=== Baseline (tree) on scaled raw features ===")
    print(metrics["report_raw"])
    print("Confusion matrix:\n", metrics["confusion_raw"])

    print("\n=== Tree on quantum-ready features (train reducido) ===")
    print(metrics["report_q"])
    print("Confusion matrix:\n", metrics["confusion_q"])

    print("\nQuantum-ready train used shape:", metrics["quantum_shape_train_used"])
    print("Quantum-ready train used range:", metrics["quantum_range_train_used"])
    print("Train used size:", metrics["train_used_size"])

    # Guardar artifacts (incluye índices originales)
    outdir = prep.save_artifacts("artifacts_qml")
    print(f"\nSaved artifacts in: {outdir}/")

    # Evaluar tamaños (opcional)
    print("\n--- Evaluating subtrain sizes (macro-F1) on quantum-ready ---")
    evaluate_subtrain_sizes(
        X_train=X_train_q,
        y_train=y_train,
        X_test=X_test_q,
        y_test=y_test,
        sizes=(500, 1000, 1500, 2000),
        random_state=123
    )


if __name__ == "__main__":
    main()
