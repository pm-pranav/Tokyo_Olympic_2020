import queries_basic
import queries_intermediate
import queries_advanced

def run_basic():
    print("\n=== Running Basic Queries ===")
    queries_basic.main()

def run_intermediate():
    print("\n=== Running Intermediate Queries ===")
    queries_intermediate.main()

def run_advanced():
    print("\n=== Running Advanced Queries ===")
    queries_advanced.main()

def main():
    print("🏅 Olympics Data Analysis Project")
    print("Select which queries to run:")
    print("1. Basic Queries")
    print("2. Intermediate Queries")
    print("3. Advanced Queries")
    print("4. Run All")

    choice = input("Enter choice (1/2/3/4): ").strip()

    if choice == "1":
        run_basic()
    elif choice == "2":
        run_intermediate()
    elif choice == "3":
        run_advanced()
    elif choice == "4":
        run_basic()
        run_intermediate()
        run_advanced()
    else:
        print("⚠ Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()