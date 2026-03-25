def calculate_average(file_path:str) -> None:
    """A func for calculating average"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:

            data = file.read().split()

            if not data:
                print("The file has nit been found")
                return

            numbers = [float(item) for item in data]

            average = sum(numbers) / len(numbers)

            print(f"The amount: {len(numbers)}")
            print(f"The average of numbers: {average}")

    except FileNotFoundError:
        print("could not find a file")
    except ValueError:
        print("The data in the file is supposed to be numeric")
    except Exception as e:
        print(f"Some error found: {e}")


calculate_average('numbers.txt')
