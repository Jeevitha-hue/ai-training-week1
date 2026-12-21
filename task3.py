# %%
%timeit [x**2 for x in range(10000)]

# Standard for loop benchmark
def square_loop():
    res = []
    for x in range(10000):
        res.append(x**2)
    return res

%timeit square_loop()

# %%
numbers = list(range(1000))

%timeit [number * 2 for number in numbers]

# %%
numbers = list(range(1000))

def using_for_loop():
    result = []

    for number in numbers:
        result.append(number * 2)

    return result

%timeit using_for_loop()

# %%

When to Use a Notebook vs. a .py File

• Use a Jupyter Notebook (.ipynb) for exploratory data analysis, data visualization, and quick prototyping where seeing immediate output alongside rich markdown notes is helpful.
• Use a Jupyter Notebook (.ipynb) when sharing interactive reports, step-by-step tutorials, or live machine learning experiments with teammates.
• Use a Python Script (.py) for production software, reusable modules, automated pipelines, and command-line tools that need to run reliably from start to finish.
• Use a Python Script (.py) when collaborating with Git version control, running automated unit tests, or using advanced IDE debugging tools.


