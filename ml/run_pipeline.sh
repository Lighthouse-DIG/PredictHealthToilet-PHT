#!/usr/bin/env bash
set -euo pipefail

#ts=$(date +"%Y-%m-%d %H:%M:%S")

# --------------------------
# DEFAULT VALUES
# --------------------------
PIPELINE_FILE=""
COMPUTE_CLUSTERS=""
SUBSCRIPTION_ID=""
RESOURCE_GROUP=""
WORKSPACE_NAME=""
FORCE_RERUN="true"

# -------------------------
# PARAMETER PARSING (key=value)
# -------------------------
for arg in "$@"; do
  case $arg in
    pipeline=*)
      PIPELINE_FILE="${arg#*=}"
      ;;
    compute=*)
      COMPUTE_CLUSTERS="${arg#*=}"
      ;;
    subscription_id=*)
      SUBSCRIPTION_ID="${arg#*=}"
      ;;
    resource_group=*)
      RESOURCE_GROUP="${arg#*=}"
      ;;
    workspace=*)
      WORKSPACE_NAME="${arg#*=}"
      ;;
    force_rerun=*)
      FORCE_RERUN="${arg#*=}"
      ;;
    *)
      echo "Unknown parameter: $arg"
      exit 1
      ;;
  esac
done

# --------------------------
# VALIDATION
# --------------------------
if [[ -z "$PIPELINE_FILE" ]]; then
  echo "ERROR: Missing required param: pipeline=<path>"
  exit 1
fi

if [[ ! -f "$PIPELINE_FILE" ]]; then
  echo "ERROR: Pipeline file not found: $PIPELINE_FILE"
  exit 1
fi

echo "Pipeline: $PIPELINE_FILE"
echo "Compute clusters: $COMPUTE_CLUSTERS"
echo "Subscription: $SUBSCRIPTION_ID"
echo "Resource group: $RESOURCE_GROUP"
echo "Workspace: $WORKSPACE_NAME"
echo "Force rerun: $FORCE_RERUN"
echo ""

start_and_wait_cluster() {
  local cluster="$1"

  echo "[${cluster}] Checking current state..."
  local status
  status=$(az ml compute show \
    --name "$cluster" \
    --subscription "$SUBSCRIPTION_ID" \
    --resource-group "$RESOURCE_GROUP" \
    --workspace-name "$WORKSPACE_NAME" \
    --query "state" -o tsv)

  echo "[${cluster}] Initial state: $status"

  case "$status" in
    Running|Idle)
      echo "[${cluster}] Already running, not calling start."
      ;;
    Stopped)
      echo "[${cluster}] Stopped -> calling start..."
      az ml compute start \
        --name "$cluster" \
        --subscription "$SUBSCRIPTION_ID" \
        --resource-group "$RESOURCE_GROUP" \
        --workspace-name "$WORKSPACE_NAME"
      ;;
    *)
      echo "[${cluster}] In transitional state '$status', will just wait for it to become Running."
      ;;
  esac

  # Now wait until it's Running/Idle or fails
  while true; do
    status=$(az ml compute show \
      --name "$cluster" \
      --subscription "$SUBSCRIPTION_ID" \
      --resource-group "$RESOURCE_GROUP" \
      --workspace-name "$WORKSPACE_NAME" \
      --query "state" -o tsv)

    echo "[${cluster}] State: $status"

    case "$status" in
      Running|Idle)
        echo "[${cluster}] ✅ Compute is running."
        break
        ;;
      Failed)
        echo "[${cluster}] ❌ Compute ended in state 'Failed'."
        return 1
        ;;
      *)
        # Still starting/creating/stopping/etc.
        sleep 5
        ;;
    esac
  done
}

# --------------------------
# START ALL CLUSTERS IN PARALLEL
# --------------------------
if [[ ! -z "$COMPUTE_CLUSTERS" ]]; then
  IFS=',' read -ra CLUSTERS <<< "$COMPUTE_CLUSTERS"

  pids=()

  for cluster in "${CLUSTERS[@]}"; do
    # run each start+wait in background subshell
    start_and_wait_cluster "$cluster" &
    pids+=($!)
  done

  echo "Waiting for all compute clusters to be running..."
  fail=0

  for pid in "${pids[@]}"; do
    if ! wait "$pid"; then
      fail=1
    fi
  done

  if (( fail != 0 )); then
    echo "❌ One or more compute clusters failed to start correctly. Aborting."
    exit 1
  fi

  echo "✅ All compute clusters are running."
fi


# --------------------------
# SUBMIT THE PIPELINE JOB
# --------------------------
echo ""
echo "Submitting pipeline..."

python load_pipeline.py \
  --pipeline_path "$PIPELINE_FILE" \
  --subscription_id "$SUBSCRIPTION_ID" \
  --resource_group "$RESOURCE_GROUP" \
  --workspace_name "$WORKSPACE_NAME" \
  --compute_clusters "$COMPUTE_CLUSTERS" \
  --force_rerun "$FORCE_RERUN"

#az ml job create \
#  --file "$PIPELINE_FILE" \
#  --resource-group "$RESOURCE_GROUP" \
#  --workspace-name "$WORKSPACE_NAME" \
#  --set inputs.execution_timestamp="${ts}" \
#  --web

echo "✅ Pipeline submitted successfully."
