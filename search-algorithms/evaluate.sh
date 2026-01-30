#!/bin/bash
#
# Evaluation script for Pacman search algorithms
# Runs the algorithm on all instances and exports metrics to CSV
#

set -e

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <output_file.csv>"
    echo "Example: $0 csv-evaluation/BFS_Graph.csv"
    exit 1
fi

if [[ ! "$1" =~ \.csv$ ]]; then
    echo "Error: Output file must have .csv extension"
    exit 1
fi

OUTPUT_CSV="$1"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INSTANCES_DIR="$SCRIPT_DIR/instances"

# Check if instances directory exists
if [ ! -d "$INSTANCES_DIR" ]; then
    echo "Error: Instances directory not found at $INSTANCES_DIR"
    exit 1
fi

# Create output directory if needed
mkdir -p "$(dirname "$OUTPUT_CSV")"

# Write CSV header
echo "Instance,Time,ExploredNodes,RemainingNodes" > "$OUTPUT_CSV"

echo "Running evaluation..."
echo "Output: $OUTPUT_CSV"
echo ""

for i in {1..10}; do
    instance_name="i$(printf "%02d" $i)"
    instance_path="$INSTANCES_DIR/$instance_name"

    if [ ! -f "$instance_path" ]; then
        echo "Warning: Instance $instance_path not found, skipping"
        continue
    fi

    echo -n "  Processing $instance_name... "

    output=$(python3 "$SCRIPT_DIR/pacman.py" "$instance_path" 2>&1)

    execution_time=$(echo "$output" | grep "Execution time" | awk '{print $4}')
    nodes_explored=$(echo "$output" | grep "# Nodes explored" | awk '{print $5}')
    queue_size=$(echo "$output" | grep "Queue size at goal" | awk '{print $6}')

    echo "$instance_name,$execution_time,$nodes_explored,$queue_size" >> "$OUTPUT_CSV"
    echo "done (${execution_time}s)"
done

echo ""
echo "Evaluation complete!"
echo "Results saved to: $OUTPUT_CSV"