import tools as t
import re
import numpy as np
import z3

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines

op_at = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
op_from = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
op_between = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

def load_operations(filename: str) -> list[tuple[str,...]]:
    lines = load_data(filename)
    operations = []
    for line in lines:
        if m := op_at.match(line):
            operations.append(("at", m.group(1), (int(m.group(2)), int(m.group(3)))))
        elif m := op_from.match(line):
            operations.append(("from", m.group(1), m.group(4), (int(m.group(2)), int(m.group(3)))))
        elif m := op_between.match(line):
            operations.append(("between", m.group(1), m.group(2), m.group(3)))
        else:
            print(f"Unknown operation: {line}")
    return operations

def run_ops(operations: list[tuple[str,...]], target="SHOVEL") -> tuple[int, int]:
    result = (-1, -1)
    locs = {} 
    remaining_ops = operations.copy()
    looking_for = {target}
    prev_len = len(remaining_ops) + 1
    while (remaining_ops) and (target not in locs) and (len(remaining_ops) < prev_len):
        prev_len = len(remaining_ops)
        new_ops = []

        for op in remaining_ops:
            match op[0]:
                case "at":
                    locs[op[1]] = op[2]
                case "from":
                    if any([f in op for f in looking_for]):
                        op1 = locs.get(op[1], None)
                        op2 = locs.get(op[2], None)
                        looking_for.update([op[1], op[2]])

                    if op[2] in locs:
                        locs[op[1]] = (locs[op[2]][0] + op[3][0], locs[op[2]][1] + op[3][1])
                    elif op[1] in locs:
                        locs[op[2]] = (locs[op[1]][0] - op[3][0], locs[op[1]][1] - op[3][1])
                    else:
                        new_ops.append(op)
                case "between":
                    if any([f in op for f in looking_for]):
                        op1 = locs.get(op[1], None)
                        op2 = locs.get(op[2], None)
                        op3 = locs.get(op[3], None)
                        looking_for.update([op[1], op[2], op[3]])

                    # If we know any of the locations, we can compute the other two. If we know both, we can compute the target.
                    if op[2] in locs and op[3] in locs:
                        locs[op[1]] = ((locs[op[2]][0] + locs[op[3]][0]) // 2, (locs[op[2]][1] + locs[op[3]][1]) // 2)
                    elif op[1] in locs and op[3] in locs:
                        locs[op[2]] = (2 * locs[op[1]][0] - locs[op[3]][0], 2 * locs[op[1]][1] - locs[op[3]][1])
                    elif op[1] in locs and op[2] in locs:
                        locs[op[3]] = (2 * locs[op[1]][0] - locs[op[2]][0], 2 * locs[op[1]][1] - locs[op[2]][1])
                    else:
                        new_ops.append(op)
                case _:
                    raise ValueError(f"Unknown operation: {op[0]}")

        remaining_ops = new_ops
    if target in locs:
        result = locs[target]
    else:
        print("Target not found.")
    #    for x in locs:
    #        print(f"{x}: {locs[x]}")

    return result

def find_related_ops(operations: list[tuple[str,...]], target="SHOVEL") -> list[tuple[str,...]]:
    related_ops = set()
    looking_for = {target}
    updated = 0
    while True:
        for p in operations:
            if any([f in p for f in looking_for]):
                related_ops.add(p)
                looking_for.update(p[1:])
        if len(related_ops) == updated:
            break
        updated = len(related_ops)
    return list(related_ops)

def add_z3_constraints(operations: list[tuple[str,...]], target="SHOVEL") -> z3.Solver:
    solver = z3.Solver()
    for op in operations:
        opcode = op[0]
        target = op[1]
        vtarget = z3.RealVector(f"{target}", 2)
        match opcode:
            case "at":
                values = op[2]
                solver.add([v == val for v, val in zip(vtarget, values)])
            case "from":
                source = op[2]
                vsource = z3.RealVector(f"{source}", 2)
                offset = op[3]
                solver.add([vtarget[i] == vsource[i] + offset[i] for i in range(2)])
            case "between":
                source1 = op[2]
                source2 = op[3]
                vsource1 = z3.RealVector(f"{source1}", 2)
                vsource2 = z3.RealVector(f"{source2}", 2)
                solver.add(2 * vtarget[0] == vsource1[0] + vsource2[0])
                solver.add(2 * vtarget[1] == vsource1[1] + vsource2[1])
            case _:
                raise ValueError(f"Unknown operation: {opcode}")

    return solver

def part_01(filename: str) -> None:
    result = 0
    operations = load_operations(filename)
    result = run_ops(operations, "SHOVEL")
    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    operations = load_operations(filename)
    related_ops = find_related_ops(operations, target="X")
    solver = add_z3_constraints(related_ops, target="X")
    if solver.check() == z3.sat:
        m = solver.model()
        X_vals = [
            float(m.evaluate(z3.Real(f"X__{i}"), model_completion=True).as_decimal(10).rstrip('?'))
            for i in range(2)
        ]
        result = (int(X_vals[0]), int(X_vals[1]))
    else:
        print("No solution found.")
    print(f"Part 2: result = {result}")

if __name__ == "__main__":
    part_01("day07s1.txt")
    part_01("day07.txt")
    print()
    #part_02("day07s1.txt")
    part_02("day07.txt")

