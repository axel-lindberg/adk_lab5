import sys

def readInput():
    data = iter(map(int, sys.stdin.read().split()))
    n = next(data)  # antal roller
    s = next(data)  # antal scener
    k = next(data)  # antal skådespelare
    roles = [set()]
    for _ in range(n):
        num = next(data)
        roles.append(set(next(data) for _ in range(num)))
    scenes = []
    for _ in range(s):
        num = next(data)
        scenes.append([next(data) for _ in range(num)])
    return n, s, k, roles, scenes

def can_play(a, r, roles, neighbors, assigned):
    if a not in roles[r]:
        return False
    for nb in neighbors[r]:
        if assigned[nb] == a:
            return False
        if a == 1 and assigned[nb] == 2:
            return False
        if a == 2 and assigned[nb] == 1:
            return False
    return True

def heuristic(n, s, k, roles, scenes):
    # Vilka roller som är med i samma scen
    neighbors = [set() for _ in range(n + 1)]
    for scene in scenes:
        for a in scene:
            for b in scene:
                if a != b:
                    neighbors[a].add(b)

    assigned = [0] * (n + 1)

    found = False
    for r1 in range(1, n + 1):
        if 1 not in roles[r1]:
            continue
        for r2 in range(1, n + 1):
            if r2 != r1 and 2 in roles[r2] and r2 not in neighbors[r1]:
                assigned[r1] = 1
                assigned[r2] = 2
                found = True
                break
        if found:
            break

    order = sorted(range(1, n + 1), key=lambda r: -len(neighbors[r]))
    used = {1, 2}
    next_super = k + 1
    for r in order:
        if assigned[r] != 0:
            continue
        # Redan använda skådespelare provas först
        candidates = sorted(roles[r], key=lambda a: a not in used)
        for a in candidates:
            if can_play(a, r, roles, neighbors, assigned):
                assigned[r] = a
                used.add(a)
                break
        else:
            assigned[r] = next_super
            next_super += 1

    return assigned

def output(n, assigned):
    actor_roles = {}
    for r in range(1, n + 1):
        actor_roles.setdefault(assigned[r], []).append(r)
    lines = [str(len(actor_roles))]
    for a, rs in actor_roles.items():
        lines.append(f"{a} {len(rs)} " + " ".join(map(str, rs)))
    sys.stdout.write("\n".join(lines) + "\n")

def main():
    n, s, k, roles, scenes = readInput()
    assigned = heuristic(n, s, k, roles, scenes)
    output(n, assigned)

if __name__ == "__main__":
    main()