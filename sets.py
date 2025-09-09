# Initial friend groups
group_A = {"Alice", "Bob", "Charlie"}
group_B = {"Charlie", "Diana", "Eve"}

print("\n--- Friend Group Analyzer ---")

# Show groups
print("Group A:", group_A)
print("Group B:", group_B)

# 1. Add new friends
group_A.add("Kevin")
group_B.update(["George", "Hannah"])
print("\nAfter adding:")
print("Group A:", group_A)
print("Group B:", group_B)

# 2. Remove friends
group_A.remove("Bob")        #breaks if not existing
group_B.discard("Zoe")      
print("\nAfter removing:")
print("Group A:", group_A)
print("Group B:", group_B)

# 3. Set operations
print("\n--- Analysis ---")
print("Common friends:", group_A.intersection(group_B))
print("Friends only in A:", group_A.difference(group_B))
print("Friends only in B:", group_B.difference(group_A))
print("All friends combined:", group_A.union(group_B))
print("Not shared by both:", group_A.symmetric_difference(group_B))
