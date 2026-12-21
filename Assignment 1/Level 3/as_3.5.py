def hanoi(n,source,destination,helper):
    if n==1:
        print(f'Move 1 from {source} to {destination}')
        return

    hanoi(n-1,source,helper,destination)

    print(f'Move {n} from {source} to {destination}')

    hanoi(n-1,helper,destination,source)

n=int(input("Enter number of disks:"))
source=input("Enter source:")
helper=input("Enter helper:")
destination=input("Enter destination:")
hanoi(n,source,destination,helper)
