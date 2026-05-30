
from timeit import repeat


setup_code = """
import random

array = []

for i in range(1_000_000):
    n = random.randint(1, 1000)
    array.append(n)

"""


test_code_merge_sort = """
from merge_sort import merge_sort

merge_sort(array)
"""

test_code_quick_sort = """
from insertion_sort import insertion_sort

insertion_sort(array)
"""

test_code_sort = """
array.sort()
"""

result = repeat(stmt=test_code_sort,
                setup=setup_code, repeat=5, number=1)
print(result)

# sort           [0.09412212499955785, 0.09348300000056042, 0.09388387500075623, 0.0944462499992369, 0.09361270800036436]
# merge_sort     [1.5878977499996836, 1.5862495830006083, 1.5860489590013458, 1.590639582998847, 1.5860577499988722]
