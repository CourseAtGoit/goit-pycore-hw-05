def caching_fibonacci():
    # Memoization store shared by the closure.
    cache = {}

    def fibonacci(n):
        # Base cases for non-positive and first positive index.
        if n<=0:
            return 0
        if n == 1:
            return 1
        # Return cached result to avoid recomputation.
        if n in cache:
            return cache[n]
        
        # Compute, cache, and return the result.
        result = fibonacci(n - 1) + fibonacci(n - 2)
        cache[n] = result
        return result

    return fibonacci

