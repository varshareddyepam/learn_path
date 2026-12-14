
def number_generator():

    print("Generator started")

    try:
        number = 1

        while number <= 5:

            received = yield number

            if received is not None:
                print("Received value:", received)

            number += 1

    except ValueError:
        print("ValueError handled inside generator")

    finally:
        print("Generator closed")


# Create generator object
gen = number_generator()

# 1. next() - Gets the next yielded value
print("Next:", next(gen))
print("Next:", next(gen))

# 2. send() - Sends a value into the generator
print("Send:", gen.send(100))

# 3. throw() - Raises an exception inside the generator
print("Throw:", gen.throw(ValueError, "Custom error"))

# 4. close() - Stops the generator
gen.close()

print("Generator execution completed")
