# Recipe Batch Scaler

Resize a recipe to a new serving count and export the scaled ingredient quantities as CSV.

## Skills demonstrated

Python CSV validation and exact rational arithmetic. The CLI uses the ratio of target to original servings and displays quantities as reduced fractions or whole numbers.

## Setup and sample

Use Python 3.10 or newer. No external packages are required. The included synthetic recipe contains the following rows.

```csv
ingredient,amount,unit
oats,1/2,cup
milk,200,ml
cinnamon,0.25,tsp
```

From the project folder, run the scaler and tests.

```sh
python3 scale.py demo.csv 2 3
python3 -m unittest -v
```

The scaler prints:

```csv
ingredient,amount,unit
oats,3/4,cup
milk,300,ml
cinnamon,3/8,tsp
```

## Limitations

The tool preserves units and scales ingredients linearly. Cooking time, unit conversion, and quantities such as “to taste” are outside its scope.

## Resume bullet

Built a Python CLI that scales CSV recipe quantities using exact rational arithmetic. Tested fractional and decimal inputs and verified that an invalid quantity aborts before any output.
