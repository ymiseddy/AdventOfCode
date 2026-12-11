import tools as t
from collections import deque
import re
from z3 import If, Int, Solver, sat, simplify


acc_add = re.compile(r"^acc = acc \+ (?P<value>-?\d+)")
acc_sub = re.compile(r"^acc = (?P<value>-?\d+) - acc")
acc_cond = re.compile(r".*if acc (?P<op>[\<\>]) (?P<value>-?\d+)")
valid_ops = r"<>"


def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines


def load_program(filename) -> list[tuple[str | None, int, str | None, int]]:
    lines = load_data(filename)
    program = deque()

    for n, line in enumerate(lines):
        op = None
        op_value = 0
        cond = None
        cond_value = 0

        m = acc_cond.match(line)
        if m:
            cond = m.group("op")
            cond_value = int(m.group("value"))
            if cond not in valid_ops:
                raise ValueError(f"Invalid operator: '{cond}' in line {n + 1}: {line}")

        m_add = acc_add.match(line)
        m_sub = acc_sub.match(line)
        if m_add:
            op = "add"
            op_value = int(m_add.group("value"))
        elif m_sub:
            op = "sub"
            op_value = int(m_sub.group("value"))
        else:
            raise ValueError(f"Invalid operation in line {n + 1}: {line}")

        program.append((op, op_value, cond, cond_value))
    return list(program)


def run_program(
    program: list[tuple[str | None, int, str | None, int]], acc: int = 2026
) -> int:
    # print(f"Starting acc={acc}")
    for n, (op, op_value, cond, cond_value) in enumerate(program):
        # print(f"Line {n+1}: acc->{acc} {op} {op_value} (cond: {cond} {cond_value})")
        if cond is not None:
            if cond == "<" and not (acc < cond_value):
                continue
            elif cond == ">" and not (acc > cond_value):
                continue

        if op == "add":
            acc += op_value
        elif op == "sub":
            acc = op_value - acc
        else:
            raise ValueError(f"Invalid operation: {op} in line {n + 1}")
        # print(f"Line {n+1}: acc: {acc}")
        # input()
    return acc


def find_solutions(
    program: list[tuple[str | None, int, str | None, int]], target=2026
) -> list[int]:
    """
    If we ran the program, what initial values would result in the target value at the end of the program?
    """
    acc_init = Int("acc_init")
    acc = acc_init

    acc_init = Int("acc_init")

    for operation, op_value, condition, condition_value in program:
        # 1. Compute the candidate new value based on operation
        if operation == "add":
            new_acc = acc + op_value
        elif operation == "sub":
            new_acc = op_value - acc
        else:
            raise ValueError(f"Unknown operation: {operation}")

        # 2. Wrap in a conditional if condition is present
        if condition == "<":
            acc = If(acc < condition_value, new_acc, acc)
        elif condition == ">":
            acc = If(acc > condition_value, new_acc, acc)
        elif condition is None:  # Handles unconditional instructions if any exist
            acc = new_acc
        else:
            raise ValueError(f"Unknown condition: {condition}")
        acc = simplify(acc)

    # Keep the expression tree compact as instructions accumulate

    # 3. Solve for all initial values that produce the target
    s = Solver()
    s.add(acc == target)

    solutions = []
    while s.check() == sat:
        val = s.model()[acc_init].as_long()
        solutions.append(val)
        s.add(acc_init != val)
        print(f"Found solution: {val}, continuing search for more solutions...")

    return solutions


def invert_interval(low, high, op, op_val):
    if low > high:
        return None
    if op == "add":
        return (low - op_val, high - op_val)
    elif op == "sub":
        return (op_val - high, op_val - low)
    raise ValueError(f"Unknown op: {op}")


def count_solutions(instructions, target=2026):
    intervals = [(target, target)]

    for op, op_val, cond, cond_val in reversed(instructions):
        next_intervals = []
        for low, high in intervals:
            if cond is None:
                inv = invert_interval(low, high, op, op_val)
                if inv:
                    next_intervals.append(inv)
            elif cond == "<":
                # Branch 1: condition true (pre-image < cond_val)
                inv = invert_interval(low, high, op, op_val)
                if inv:
                    t_lo, t_hi = inv[0], min(inv[1], cond_val - 1)
                    if t_lo <= t_hi:
                        next_intervals.append((t_lo, t_hi))
                # Branch 2: condition false (acc unchanged, >= cond_val)
                f_lo, f_hi = max(low, cond_val), high
                if f_lo <= f_hi:
                    next_intervals.append((f_lo, f_hi))
            elif cond == ">":
                # Branch 1: condition true (pre-image > cond_val)
                inv = invert_interval(low, high, op, op_val)
                if inv:
                    t_lo, t_hi = max(inv[0], cond_val + 1), inv[1]
                    if t_lo <= t_hi:
                        next_intervals.append((t_lo, t_hi))
                # Branch 2: condition false (acc unchanged, <= cond_val)
                f_lo, f_hi = low, min(high, cond_val)
                if f_lo <= f_hi:
                    next_intervals.append((f_lo, f_hi))

        # Merge overlapping or adjacent intervals
        next_intervals.sort()
        merged = []
        for lo, hi in next_intervals:
            if merged and lo <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
            else:
                merged.append((lo, hi))
        intervals = merged

    # Sum the lengths of all disjoint intervals without expanding them
    return sum(hi - lo + 1 for lo, hi in intervals)


def part_01(filename: str) -> None:
    result = 0
    program = load_program(filename)
    result = run_program(program)
    print(f"Part 1: result = {result}")


def part_02(filename: str) -> None:
    program = load_program(filename)
    result = count_solutions(program)
    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    part_01("day11s1.txt")
    part_01("day11.txt")
    print()
    part_02("day11s1.txt")
    part_02("day11.txt")
