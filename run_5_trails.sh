cd ~/subika/SWE-agent
source .venv/bin/activate

BASE="tasks/java_tasks_sweagent.jsonl"

for t in 1 2 3 4 5; do
  sweagent run-batch \
    --config config/default.yaml \
    --config config/opus47.yaml \
    --instances.type file \
    --instances.path "$BASE" \
    --instances.deployment.platform linux/amd64 \
    --suffix "_trial_${t}" \
    --redo_existing false \
    --num_workers 4
done