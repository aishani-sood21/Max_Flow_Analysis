CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -O2

# Directories
DAG_DIR = dag_maxflow
EK_DIR = edmonds_karp
DINIC_DIR = dinic
PR_DIR = push_relabel
CASE_NET = case_studies/network_routing
CASE_IMAGE = case_studies/image_segmentation
CASE_AIRLINE = case_studies/airline_scheduling

# Executables
DAG_BIN = $(DAG_DIR)/dag_maxflow
EK_BIN = $(EK_DIR)/edmonds_karp
DINIC_BIN = $(DINIC_DIR)/dinic
PR_BIN = $(PR_DIR)/push_relabel
CASE_NET_BIN = $(CASE_NET)/network_routing
CASE_IMAGE_BIN = $(CASE_IMAGE)/image_segmentation
CASE_AIRLINE_BIN = $(CASE_AIRLINE)/airline_scheduling

# All targets
ALL_BINS = $(DAG_BIN) $(EK_BIN) $(DINIC_BIN) $(PR_BIN) $(CASE_NET_BIN) $(CASE_IMAGE_BIN) $(CASE_AIRLINE_BIN)

.PHONY: all algorithms case_studies clean help run_all test

# Default target
all: algorithms case_studies

# Build all algorithms
algorithms: $(DAG_BIN) $(EK_BIN) $(DINIC_BIN) $(PR_BIN)

# Build all case studies
case_studies: $(CASE_NET_BIN) $(CASE_IMAGE_BIN) $(CASE_AIRLINE_BIN)

# Individual algorithm builds
$(DAG_BIN): $(DAG_DIR)/main.cpp $(DAG_DIR)/dag_maxflow.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) $(DAG_DIR)/main.cpp -o $(DAG_BIN)

$(EK_BIN): $(EK_DIR)/main.cpp $(EK_DIR)/edmonds_karp.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) $(EK_DIR)/main.cpp -o $(EK_BIN)

$(DINIC_BIN): $(DINIC_DIR)/main.cpp $(DINIC_DIR)/dinic.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) $(DINIC_DIR)/main.cpp -o $(DINIC_BIN)

$(PR_BIN): $(PR_DIR)/main.cpp $(PR_DIR)/push_relabel.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) $(PR_DIR)/main.cpp -o $(PR_BIN)

# Case study builds
$(CASE_NET_BIN): $(CASE_NET)/Edmonds-Karp_Implementation.cpp $(EK_DIR)/edmonds_karp.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) -I. $(CASE_NET)/Edmonds-Karp_Implementation.cpp -o $(CASE_NET_BIN)

$(CASE_IMAGE_BIN): $(CASE_IMAGE)/Edmonds-Karp_Implementation.cpp $(EK_DIR)/edmonds_karp.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) -I. $(CASE_IMAGE)/Edmonds-Karp_Implementation.cpp -o $(CASE_IMAGE_BIN)

$(CASE_AIRLINE_BIN): $(CASE_AIRLINE)/Edmonds-Karp_Implementation.cpp $(EK_DIR)/edmonds_karp.h common/max_flow_base.h
	$(CXX) $(CXXFLAGS) -I. $(CASE_AIRLINE)/Edmonds-Karp_Implementation.cpp -o $(CASE_AIRLINE_BIN)

# Run all algorithms
run_all: algorithms
	@echo "\n========== Running DAG MaxFlow =========="
	@./$(DAG_BIN)
	@echo "\n========== Running Edmonds-Karp =========="
	@./$(EK_BIN)
	@echo "\n========== Running Dinic's Algorithm =========="
	@./$(DINIC_BIN)
	@echo "\n========== Running Push-Relabel =========="
	@./$(PR_BIN)

# Run all case studies
run_case_studies: case_studies
	@echo "\n========== Case Study 1: Network Routing and Reliability =========="
	@./$(CASE_NET_BIN)
	@echo "\n========== Case Study 2: Image Segmentation =========="
	@./$(CASE_IMAGE_BIN)
	@echo "\n========== Case Study 3: Airline Crew Scheduling =========="
	@./$(CASE_AIRLINE_BIN)

# Run everything
test: run_all run_case_studies

# Clean all binaries
clean:
	rm -f $(ALL_BINS)

# Help message
help:
	@echo "FlowMax - Maximum Flow Algorithms Implementation"
	@echo ""
	@echo "Available targets:"
	@echo "  all              - Build all algorithms and case studies (default)"
	@echo "  algorithms       - Build only algorithm implementations"
	@echo "  case_studies     - Build only case study applications"
	@echo ""
	@echo "Individual algorithms:"
	@echo "  $(DAG_BIN)       - Build DAG MaxFlow"
	@echo "  $(EK_BIN)        - Build Edmonds-Karp"
	@echo "  $(DINIC_BIN)     - Build Dinic's Algorithm"
	@echo "  $(PR_BIN)        - Build Push-Relabel"
	@echo ""
  @echo "Case studies:"
	@echo "  $(CASE_NET_BIN)  - Build Network Routing case"
	@echo "  $(CASE_IMAGE_BIN) - Build Image Segmentation case"
	@echo "  $(CASE_AIRLINE_BIN) - Build Airline Scheduling case"
	@echo ""
	@echo "Run targets:"
	@echo "  run_all          - Run all algorithm tests"
	@echo "  run_case_studies - Run all case studies"
	@echo "  test             - Run all algorithms and case studies"
	@echo ""
	@echo "  clean            - Remove all binaries"
	@echo "  help             - Show this help message"
