numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("--- For Loop Example ---")
for num in numbers:
    # 1. CONTINUE: Skip even numbers and jump to the next iteration
    if num % 2 == 0:
        continue

    # 2. PASS: Placeholder for future logic (does nothing)
    elif num == 3:
        pass  # You might add special handling for 3 later
        print("Found 3 (handled with pass)")

    # 3. BREAK: Exit the loop completely when hitting 7
    elif num == 7:
        print("Hit 7! Breaking out of the loop.")
        break

    # 4. ELSE: Runs for remaining odd numbers (1, 5)
    else:
        print(f"Processing odd number: {num}")

print("\n--- While Loop Example ---")
count = 0
while count < 5:
    count += 1
    if count == 2:
        continue  # Skips printing 2
    if count == 4:
        break     # Stops loop before printing 4 or 5
    print(f"Count is: {count}")
