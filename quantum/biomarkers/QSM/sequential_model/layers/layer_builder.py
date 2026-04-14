from __future__ import annotations

from .embedding_layer.angle_embedding_layer import AngleEmbeddingLayer
from .variational_layer.basic_entangler_variational_layer import BasicEntanglerVariationalLayer
from .variational_layer.dense_variational_layer import DenseVariationalLayer


class LayerBuilder:
    @staticmethod
    def build_layer_from_json_config(json_config: dict):
        layer_type = json_config.get("layer_type")
        layer_name = json_config.get("layer_name")

        if layer_type == "variational_layer":
            if layer_name == "dense_variational_layer":
                return DenseVariationalLayer()
            if layer_name == "basic_entangler_variational_layer":
                return BasicEntanglerVariationalLayer()
            raise ValueError(f"Unknown variational layer_name: {layer_name!r}")

        if layer_type == "embedding_layer":
            if layer_name == "angle_embedding_layer":
                return AngleEmbeddingLayer()
            raise ValueError(f"Unknown embedding layer_name: {layer_name!r}")

        raise ValueError(f"Unknown layer_type: {layer_type!r}")
