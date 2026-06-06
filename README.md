# E-Commerce Product Recommendation Engine

An algorithmic, content-based recommendation engine built entirely from scratch using pure Data Structures and Algorithms (DSA) in Python. This project simulates backend engineering logic used by major e-commerce platforms to suggest products based on user interaction history (views, cart additions, and purchases).

## Features

* **Algorithmic Efficiency:** Built without heavy Machine Learning libraries to demonstrate a fundamental understanding of space and time complexity.
* **O(1) Data Lookups:** Utilizes HashMaps (Dictionaries) for instant product and user profile retrieval.
* **Optimized Ranking:** Implements Min-Heaps (Priority Queues) via Python's `heapq` to efficiently calculate and extract the "Top N" product recommendations in `O(P log N)` time, avoiding expensive `O(P log P)` full-catalog sorts.
* **Set Theory Filtering:** Uses Hash Sets for `O(1)` validation to ensure users are not recommended products they have already purchased.
* **Dynamic Affinity Scoring:** Ranks products based on weighted user actions (Views = +1, Cart = +3, Purchase = +5) against categorical metadata.

## Tech Stack

* **Language:** Python 3.x
* **Core Concepts:** HashMaps, Sets, Priority Queues (Heaps), Sorting, Time Complexity Optimization.
* **Dependencies:** None. Strictly relies on Python standard libraries.

## Repository Structure

```text
E-Commerce-Product-Recommendation-Engine/
|-- .gitignore
|-- README.md
|-- requirements.txt
|-- main.py
|-- images/
|   |-- VSCode_Screenshot.png
|   |-- Terminal_output.png
|-- src/
|   |-- __init__.py
|   |-- engine.py
|   |-- models.py

```

## Installation and Execution

1. Clone the repository:

```bash
git clone [https://github.com/m-karthikeya/E-Commerce-Product-Recommendation-Engine.git](https://github.com/m-karthikeya/E-Commerce-Product-Recommendation-Engine.git)
cd E-Commerce-Product-Recommendation-Engine

```

2. Create and activate a virtual environment:

**Windows:**

```cmd
python -m venv venv
venv\Scripts\activate

```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate

```

3. Run the interactive CLI application:

```bash
python main.py

```

## Visual Showcase

### Core Algorithm Implementation
The following screenshot highlights the core recommendation logic in `src/engine.py`. It demonstrates the use of HashMaps for category tallying and a fixed-size Min-Heap (`heapq.heappushpop`) to maintain the Top N highest-scoring products in highly optimized `O(P log N)` time complexity.

![Core Recommendation Algorithm and Heap Logic](images/VSCode_Screenshot.png)

### Interactive Engine Execution
This screenshot demonstrates the engine running in the terminal. The system tracks a user's interactions (purchasing and viewing items), calculates dynamic affinity scores based on item categories, successfully filters out already-purchased inventory, and returns the highest-scoring recommendations.

![Command Line Interface Execution Output](images/Terminal_output.png)

### Core Algorithm Implementation

The following screenshot highlights the core recommendation logic in `src/engine.py`. It demonstrates the use of HashMaps for category tallying and a fixed-size Min-Heap (`heapq.heappushpop`) to maintain the Top N highest-scoring products in highly optimized `O(P log N)` time complexity.

### Interactive Engine Execution

This screenshot demonstrates the engine running in the terminal. The system tracks a user's interactions (purchasing and viewing items), calculates dynamic affinity scores based on item categories, successfully filters out already-purchased inventory, and returns the highest-scoring recommendations.

## System Design and Complexity Notes

* **Space Complexity:** `O(U + P)` where `U` is the number of users and `P` is the number of products, stored in memory via HashMaps. The recommendation heap requires `O(N)` space where `N` is the requested number of top recommendations.
* **Time Complexity (Recommendation Generation):** `O(P log N)`. Calculating scores requires iterating through all valid products `O(P)`. Maintaining the Top N heap takes `O(log N)` for each insertion, making it highly scalable compared to traditional array sorting algorithms.
