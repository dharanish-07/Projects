def hanoi_solver(n):
    rod1 = list(range(n, 0, -1))
    rod2=[]
    rod3=[]
    result=[]
    def move(n,source,helper,destination):
        if n==0:
            return
        move(n-1,source,destination,helper)
        disk=source.pop()
        destination.append(disk)
        result.append(f"{rod1} {rod2} {rod3}")

        move(n-1,helper,source,destination)
    result.append(f"{rod1} {rod2} {rod3}")
    move(n, rod1, rod2, rod3)

    return "\n".join(result)
print(hanoi_solver(5))
