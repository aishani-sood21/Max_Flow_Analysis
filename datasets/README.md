# How to Use the Dataset Generator

This guide shows how to generate a new graph dataset and test it against your C++ algorithms.

## 1\. How to Generate a New Dataset

Use the `generate_graph.py` script and redirect (using `>`) its output into a new `.txt` file.

### Example:

This command creates a new graph file named `my_new_graph.txt` in the `datasets` folder. The graph will have 500 nodes, be dense, and have edge capacities between 10 and 50.

```bash
python datasets/generate_graph.py --nodes 500 --type dense --min-capacity 10 --max-capacity 50 > datasets/my_new_graph.txt
```
### Also if we want to generate new dataset for the unit weight graph cd into the UNIT WEIGTHS folder and do the exact same thing as it also contains the same generator file.


## 2\. How to Test That New Dataset

First, make sure your algorithms are compiled:

```bash
make algorithms
```

Next, use `cat` to read your new file and pipe (`|`) its content as input to the algorithm you want to test.

### Example:

This command tests your new graph against **Dinic's Algorithm**:

```bash
cat datasets/my_new_graph.txt | ./dinic/dinic
```

The expected output will look like this:

```
Algorithm: Dinic's
Nodes: 500, Edges: 62375
Execution Time: 5123 microseconds
Maximum Flow: 7492
```

To test **other algorithms**, just change the final command:

```bash
# Test Edmonds-Karp
cat datasets/my_new_graph.txt | ./edmonds_karp/edmonds_karp

# Test Push-Relabel
cat datasets/my_new_graph.txt | ./push_relabel/push_relabel
```


<img width="705" height="778" alt="image" src="https://github.com/user-attachments/assets/6e67a84f-4a2e-4f25-90bb-516cae04b688" />

