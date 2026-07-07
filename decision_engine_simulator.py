"""
               DECISION ENGINE SIMULATOR


====================================================================

Author  : Shahroze
Language: Python 3
Version : 2.0

Description:

Decision Engine Simulator is a Python-based decision support system
that evaluates multiple products or options using a weighted scoring
model. It helps users make objective decisions by assigning importance
(weights) to different evaluation factors and comparing products based
on those criteria.

The program supports both benefit factors (higher values are better)
and cost factors (lower values are better). It normalizes all input
values using Min-Max Normalization, calculates weighted scores,
generates a ranked list of products, explains each product's score,
and recommends the best overall option.

Key Features:

• Dynamic user-defined evaluation factors
• Support for Benefit and Cost criteria
• Min-Max Normalization (0–1 scale)
• Weighted scoring model
• Product ranking from highest to lowest score
• Detailed explanation of score contributions
• Automatic best product recommendation
• Input validation with meaningful error messages

Concepts Demonstrated:

• Object-Oriented Programming (OOP)
• Classes and Objects
• Dictionaries and Lists
• List Comprehensions
• Exception Handling
• Lambda Functions
• Sorting with Custom Keys
• Min-Max Normalization
• Weighted Decision-Making Algorithm

====================================================================
"""

class DecisionEngine:
    def __init__(self, factors, weight, products, factor_types):
        self.factors = factors
        self.weight = weight
        self.products = products
        self.factor_types = factor_types
        if len(self.factors) != len(self.weight):
            raise ValueError("Factors and weights must have same length")

        for product, values in self.products.items(): # .item() is a dictionary method used to return both key and value as pairs
            if len(values) != len(self.factors): # values contains all the numbers of one product
                raise ValueError(
                    f"{product} must have {len(self.factors)} values"
                )
    
    def normalize(self):
           normalized = {}
           # create empty lists for each product like
           # normalized = {
           #     "PhoneA": [],
           #     "PhoneB": [],
           #     "PhoneC": []
           # }
           for product in self.products:
               normalized[product] = []

           # Loop runs once per factor: battery → price → specs → ..
           for i in range(len(self.factors)):
               # collect all product values for that factor
               # e.g. battery values = [5000, 4500, 6000]
               factor_values = [
                   self.products[product][i]
                   for product in self.products
               ]

               minimum = min(factor_values)
               maximum = max(factor_values)

               # normalize each product value one by one
               for product in self.products:

                   x = self.products[product][i] # i means iteration and it starts from o index and goes upto last product

                   if maximum == minimum:
                       norm_value = 1

                   else:
                       factor_name = self.factors[i] # here i=0 , so first factor name will be stored

                       if self.factor_type(factor_name) == "benefit":

                           norm_value = (
                               (x - minimum)
                               / (maximum - minimum)
                           )

                       else:     # if factor type is 'cost', then formula in else block will run
                           norm_value = (
                               (maximum - x)
                               / (maximum - minimum)
                           )
                   # benefit (higher = better): score = (x − min) ÷ (max − min)
                   # cost (lower = better): score = (max − x) ÷ (max − min)

                   normalized[product].append(norm_value)   # it means normalized["PhoneA"].append(0.33)
                   # so it will become like :
                   # normalized = {
                   #     "PhoneA": [0.33],
                   #     "PhoneB": [],
                   #     "PhoneC": []
                   # }
                   # when both loops finish, every product has a full list of 0–1 scores
                   # we repeat same procedure with coming factors like price, specs etc and finally got something like :
                   # | Product | Battery | Price |
                   # | PhoneA | 0.33 | 0.6 |
                   # | PhoneB | 0    |  1 |
                   # | PhoneC | 1    |  0 |

           return normalized

    def weighted_score(self):
        normalized = self.normalize()
        results = {}
        for product in normalized:
            score = sum(
                self.weight[i] * normalized[product][i]
                for i in range(len(self.factors))
            )
            results[product] = score # store each product score
        return results
    
    def factor_type(self, factor_name):
        if factor_name not in self.factor_types:
            raise ValueError(
                f"{factor_name} type is missing"
            )

        factor_type = (
            self.factor_types[factor_name].lower()
           )

        if factor_type not in ["benefit", "cost"]:
            raise ValueError(
                f"{factor_name} must be 'benefit' or 'cost'"
            )

        return factor_type

    def rank_products(self):
        scores = self.weighted_score()
        return sorted(scores.items(), key=lambda x: x[1], reverse=True)
    # scores.items() converts dictionary into pairs, key is the rule of sorting, lambda is an anonymous function
    # which take x as a pair and x[1] represents 2nd value of each pair. reverse=True tell us to sort from higher to lower

    def explain_ranking(self):
        # explain_ranking() shows how each product
        # got its final score

        normalized = self.normalize()

        explanations = {}

        for product in self.products:

            explanation = []

            for i in range(len(self.factors)):

                factor = self.factors[i]

                # importance of factor
                weight = self.weight[i]

                # normalized score (0 to 1)
                value = normalized[product][i]

                # actual contribution to final score
                impact = value * weight

                explanation.append(
                    f"{factor}: "
                    f"value={value:.2f}, "
                    f"weight={weight}, "
                    f"impact={impact:.2f}"
                )

            explanations[product] = explanation

        return explanations

    # helps understand WHY a product ranked
    # higher or lower

    def best_product(self):
        scores = self.weighted_score()
        return max(scores, key=scores.get)
    # we use scores inside max function because we want to search from scores dictionary.
    # key=scores.get tell python to compare using dictionary values/scores , not keys.

n = int(input('How many factors to enter ?'))
factors = []
factor_types = {}
for i in range(n):
    f = input(f'Enter factor : {i + 1} :') # {i+1} starts counting from 1 not from 0
    factors.append(f)

    while True:

        f_type = input(
            f"Enter type for {f} "
            f"(benefit/cost): "
        ).lower()

        if f_type in ["benefit", "cost"]:

            factor_types[f] = f_type

            break

        else:
            print(
                "Type must be benefit or cost"
            )

weights = []
for f in factors:
    w = float(input(f'Enter weight : {f}'))
    weights.append(w)
if round(sum(weights), 2) != 1: # 2 means round number to 2 decimal places 0.33333 → 0.33
    raise ValueError("Weights must sum to 1")

m = int(input('How many products ?'))
products = {}
for i in range(m):
    name = input(f'\nEnter product name {i + 1} :')
    values = []
    for f in factors:
        v = float(input(f'Enter {f} value for {name}: '))
        values.append(v)
    products[name] = values

engine = DecisionEngine(factors, weights, products, factor_types)

normalized_data = engine.normalize()
for product, values in normalized_data.items():
    print(product,[round(v, 2) for v in values])

print("\nScores:")
scores = engine.weighted_score()
for product, score in scores.items():
    print(f"{product}: {score:.2f}")

print("\nRanking:")
ranking = engine.rank_products()
for i, (product, score) in enumerate(ranking, start=1):
    print(f"{i}. {product} → {score:.2f}")

explanations = engine.explain_ranking()

for product, details in explanations.items():
    print(f"\n{product} reasoning:")

    for d in details:
        print("-", d)

print("\nBest Product:")
print(engine.best_product())