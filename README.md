## Codesaga Day58 (of my codesaga journey)
# Topic- Lambda, Closures & Decorators

## 📙 Topics Covered
Today I learned how Lambda Functions, Closures, and Decorators work together and how they can be used in practical Python programs.

### 1. Lambda Functions
- Lambda creates a small anonymous function.
- It can accept multiple arguments.
- It contains a single expression.
- The expression's result is returned automatically.
- Lambda functions can be passed as arguments to other functions.
- A lambda can access variables from its enclosing scope.
- Variables referenced by a lambda are looked up when the lambda is called, not necessarily when it is created.

### 2. Closures
- A closure is an inner function that retains access to variables from its enclosing function.
- The enclosing function can finish execution while the inner function continues to access those variables.
- Each separate call to the enclosing function creates its own independent closure state.
- Multiple calls to the same closure share its retained state.
- `nonlocal` allows an inner function to modify a variable from its enclosing function's scope.

### 3. Decorators
- A decorator takes a function as an argument.
- It creates or returns a wrapper function.
- The wrapper adds extra behaviour around the original function.
- The original function can be called inside the wrapper.
- `*args` and `**kwargs` allow the wrapper to receive different arguments.
- Returning the original function's result preserves its return value.
- `@decorator` is shorthand for assigning the decorated function back to its original name.

### 4. Decorator Stacking
Multiple decorators can be applied to one function.
The decorators are applied from the bottom upwards.
Each decorator can add its own behaviour while passing the function through the next wrapper.

## Practical Learning
Today I practised:
- Passing lambda functions as operations.
- Creating independent closure states.
- Updating enclosing variables using `nonlocal`.
- Using decorators for calculation monitoring.
- Preserving function return values through wrappers.
- Applying multiple decorators to functions.
- Understanding how closures and lambda functions work together.
- Tracing function calls, variable values, and return flow.

## Key Understanding
A lambda can be passed as an operation, a closure can retain changing state, and a decorator can add behaviour around a function.
These concepts can work together to build reusable and flexible Python programs.

## Status
- day 58 complete 
