# Decision Engine Simulator

A Python-based decision support system that helps users compare multiple products or options using a weighted scoring algorithm. The application evaluates alternatives based on user-defined criteria, normalizes the data, calculates weighted scores, ranks all products, and recommends the best option.

---

## Overview

Making decisions becomes difficult when multiple products have different strengths and weaknesses. This project solves that problem by allowing users to define evaluation factors, assign importance (weights), and compare products objectively instead of relying on intuition.

The program uses **Min-Max Normalization** to bring all factor values onto a common scale before calculating the final weighted score.

---

## Table of Contents

- Overview
- Features
- Concepts Demonstrated
- Project Structure
- How It Works
- Example Output
- Algorithm
- Formula Used
- Error Handling
- Future Improvements
- Author
- License

## Requirements

- Python 3.10+
- No external libraries required

## Features

* Dynamic number of evaluation factors
* User-defined products/options
* Supports **Benefit** factors (higher values are better)
* Supports **Cost** factors (lower values are better)
* Min-Max Normalization
* Weighted Scoring Algorithm
* Product Ranking
* Detailed explanation of each product's score
* Automatic recommendation of the best product
* Input validation with meaningful error messages

---

## Skills Demonstrated

* Object-Oriented Programming (OOP)
* Classes and Objects
* Dictionaries
* Lists
* List Comprehensions
* Exception Handling
* Lambda Functions
* Sorting
* Min-Max Normalization
* Weighted Decision-Making

---

## Technologies Used

- Python
- Object-Oriented Programming
- Dictionaries
- List Comprehensions
- Exception Handling

## Project Highlights

- Object-Oriented Design
- Dynamic User Input
- Weighted Scoring Algorithm
- Min-Max Normalization
- Explainable Decision Making

## Explainable Results:
The application not only ranks products but also explains how each factor contributed to the final score, making the decision process transparent.

## Project Structure

```
DecisionEngineSimulator/
│
├── decision_engine.py
└── README.md
```

---

## How It Works

### Step 1

Enter the evaluation factors.

Example:

```
Battery
Price
Camera
Storage
```

---

### Step 2

Specify the type of each factor.

```
Battery → Benefit
Price → Cost
Camera → Benefit
Storage → Benefit
```

---

### Step 3

Assign a weight to every factor.

Example:

```
Battery = 0.35
Price = 0.25
Camera = 0.25
Storage = 0.15
```

The weights must add up to **1.0**.

---

### Step 4

Enter the products and their corresponding values.

Example:

| Product | Battery | Price | Camera | Storage |
| ------- | ------: | ----: | -----: | ------: |
| Phone A |    5000 |   850 |     48 |     128 |
| Phone B |    4500 |   700 |     64 |     256 |
| Phone C |    6000 |   950 |     50 |     128 |

---

### Step 5

The program performs the following operations:

* Normalizes all values using Min-Max Normalization.
* Calculates weighted scores.
* Ranks every product.
* Explains how each factor contributed to the final score.
* Recommends the best product.

---

## Example Output

```
Normalized Values

Phone A [0.50, 0.40, 0.20, 0.00]
Phone B [0.00, 1.00, 1.00, 1.00]
Phone C [1.00, 0.00, 0.40, 0.00]

Scores

Phone A : 0.40
Phone B : 0.75
Phone C : 0.46

Ranking

1. Phone B
2. Phone C
3. Phone A

Best Product

Phone B
```

---

## Algorithm

1. Accept evaluation factors.
2. Accept factor types (Benefit or Cost).
3. Accept factor weights.
4. Validate that weights sum to **1**.
5. Accept product values.
6. Normalize each factor using Min-Max Normalization.
7. Multiply normalized values by their corresponding weights.
8. Sum the weighted values.
9. Rank products by their final scores.
10. Recommend the product with the highest score.

---

## Formula Used

### Benefit Factor

```
(x - minimum) / (maximum - minimum)
```

### Cost Factor

```
(maximum - x) / (maximum - minimum)
```

### Weighted Score

```
Final Score = Σ (Normalized Value × Weight)
```

---

## Error Handling

The application validates:

* Factor and weight count must match.
* Every product must contain values for all factors.
* Factor type must be either **Benefit** or **Cost**.
* Weights must sum to **1.0**.

Meaningful exceptions are raised whenever invalid input is detected.

---

## Future Improvements

* Support JSON input files
* Export ranking to CSV
* Interactive command-line menu
* Visualization of weighted scores
* GUI using Tkinter
* Web interface using Flask
* Implement TOPSIS, AHP, and ELECTRE
* Web version using Flask or Django.

---

## Author

**Shahroze**

Aspiring Machine Learning Engineer with a passion for solving real-world problems using Python, data science, and AI.

---

## License

This project is released for educational and portfolio purposes.
