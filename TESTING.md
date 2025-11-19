
##  Running & Saving Individual Tests

Use the following command structure to run a specific algorithm on a dataset and automatically save the output to a `datasets_output` folder.

### Command Structure

```bash
mkdir -p <ALGO_DIR>/datasets_output && cat datasets/<DATASET_FILE> | ./<ALGO_DIR>/<EXECUTABLE> > <ALGO_DIR>/datasets_output/<OUTPUT_NAME>.txt 2>&1
````

### Real Examples

**1. Run Dinic on a specific file:**

```bash
mkdir -p dinic/datasets_output && cat datasets/V400_sparse_unit.txt | ./dinic/dinic > dinic/datasets_output/V400_sparse_unit.txt 2>&1
```

**2. Run Edmonds-Karp on a specific file:**

```bash
mkdir -p edmonds_karp/datasets_output && cat datasets/V15_dense_large.txt | ./edmonds_karp/edmonds_karp > edmonds_karp/datasets_output/V15_dense_large.txt 2>&1
```

**3. Run DAG Max Flow on an acyclic file:**

```bash
mkdir -p dag_maxflow/datasets_output && cat datasets/SPECIAL_V400_acyclic_unit.txt | ./dag_maxflow/dag_maxflow > dag_maxflow/datasets_output/SPECIAL_V400_acyclic_unit.txt 2>&1
```

