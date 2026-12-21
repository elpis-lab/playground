"""Bidirectional RRT with shortcutting and action-limit-aware interpolation."""

import numpy as np

from .geometry import difference, wrap


def interpolate(a, b, limits):
    delta = difference(a, b)
    count = max(1, int(np.ceil(np.max(np.abs(delta) / limits) - 1e-8)))
    points = a + np.arange(1, count + 1)[:, None] / count * delta
    points[:, 2] = wrap(points[:, 2])
    return points


def edge(world, a, b, limits):
    # Check halfway between actions too, to avoid crossing thin obstacles.
    points = interpolate(a, b, limits)
    previous = a
    for point in points:
        middle = previous + difference(previous, point) / 2
        if world.collision(middle) or world.collision(point):
            return None
        previous = point
    return list(points)


def cost(a, b, limits):
    return np.max(np.abs(difference(a, b)) / limits)


def plan(world, start, goal, limits, rng, iterations=250, smooth=60):
    # Generated scenes can have positive object gaps smaller than our planning
    # buffer. A grasp preserves those gaps. Accept the physically valid root so
    # it can move into clear space; all new samples and edge midpoints still use
    # the normal clearance. Reject actual overlap even at the root.
    if world.collision(start, margin=0.0) or world.collision(goal) or not world.connected(start, goal):
        return None
    direct = edge(world, start, goal, limits)
    if direct is not None:
        return [start] + direct
    trees = [([start], [-1]), ([goal], [-1])]
    flipped = False

    def extend(tree, target):
        nodes, parents = tree
        delta = np.asarray(nodes) - target
        delta[:, 2] = wrap(delta[:, 2])
        nearest = int(np.argmin(np.max(np.abs(delta) / limits, axis=1)))
        previous = nodes[nearest]
        for point in interpolate(previous, target, limits):
            midpoint = previous + difference(previous, point) / 2
            if world.collision(midpoint) or world.collision(point):
                return nearest, False
            nodes.append(point)
            parents.append(nearest)
            nearest = len(nodes) - 1
            previous = point
        return nearest, True

    def trace(tree, index):
        path = []
        while index != -1:
            path.append(tree[0][index])
            index = tree[1][index]
        return path[::-1]

    for _ in range(iterations):
        if len(trees[0][0]) > len(trees[1][0]):
            trees.reverse()
            flipped = not flipped
        sample = np.array([
            rng.uniform(world.radius + .01, world.bounds[0] - world.radius - .01),
            rng.uniform(world.radius + .01, world.bounds[1] - world.radius - .01),
            rng.uniform(-np.pi, np.pi), rng.uniform(world.radius, world.arm_max),
        ])
        first, _ = extend(trees[0], sample)
        second, reached = extend(trees[1], trees[0][0][first])
        if reached:
            path = trace(trees[0], first) + trace(trees[1], second)[-2::-1]
            if flipped:
                path.reverse()
            for _ in range(smooth):
                i, j = sorted(rng.integers(0, len(path), size=2))
                if j - i <= 1 or cost(path[i], path[j], limits) >= j - i:
                    continue
                shortcut = edge(world, path[i], path[j], limits)
                if shortcut is not None and len(shortcut) < j - i:
                    path[i + 1:j + 1] = shortcut
            return path
    return None
