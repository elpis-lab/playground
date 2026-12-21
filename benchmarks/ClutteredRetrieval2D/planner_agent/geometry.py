"""Collision model built only from the observation and the fixed room bounds."""

from functools import cached_property

import numpy as np
from shapely import Point, Polygon, box, get_parts, unary_union


def wrap(angle):
    return (angle + np.pi) % (2 * np.pi) - np.pi


def rotation(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]])


def difference(a, b):
    delta = np.asarray(b) - a
    delta[2] = wrap(delta[2])
    return delta


class World:
    """Oriented-box and circle collision tests, including the carried object.

    The room defaults to [0, 2.5]^2 for retrieval. Other tasks may supply room
    bounds and decomposed obstacle rectangles. Robot geometry comes from the
    supplied observation.
    """

    def __init__(self, state, held=None, grasp=None, *, bounds=(2.5, 2.5), rectangles=None):
        self.state = state
        self.bounds = np.asarray(bounds, dtype=float)
        self.objects = {obj.name: obj for obj in state}
        robot = self.objects["robot"]
        self.q = np.array([state.get(robot, f) for f in ("x", "y", "theta", "arm_joint")])
        self.radius = state.get(robot, "base_radius")
        self.gripper = np.array([state.get(robot, "gripper_width"), state.get(robot, "gripper_height")])
        self.arm_max = state.get(robot, "arm_length")
        self.rectangles = {} if rectangles is None else rectangles
        if rectangles is None:
            for name, obj in self.objects.items():
                if name == "robot":
                    continue
                angle = state.get(obj, "theta")
                half = np.array([state.get(obj, "width"), state.get(obj, "height")]) / 2
                center = np.array([state.get(obj, "x"), state.get(obj, "y")]) + rotation(angle) @ half
                self.rectangles[name] = (center, angle, half)
        self.held = held
        self.relative = None
        if held is not None:
            q = self.q if grasp is None else grasp
            center, angle, half = self.rectangles[held]
            tip = q[:2] + rotation(q[2]) @ np.array([q[3] + self.gripper[0] / 2, 0])
            self.relative = (rotation(-q[2]) @ (center - tip), wrap(angle - q[2]), half)
        names = [n for n in self.rectangles if n != held and n != "target_region"]
        self.names = names
        self.centers = np.array([self.rectangles[n][0] for n in names])
        angles = np.array([self.rectangles[n][1] for n in names])
        self.axes = np.array([rotation(a) for a in angles])
        self.half = np.array([self.rectangles[n][2] for n in names])

    @cached_property
    def base_components(self):
        """Connected free regions for the circular base, before arm constraints."""
        blocked = []
        corners = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]])
        for center, axes, half in zip(self.centers, self.axes, self.half):
            polygon = Polygon((corners * half) @ axes.T + center)
            blocked.append(polygon.buffer(self.radius + 0.0002, quad_segs=16))
        room = box(self.radius, self.radius, *(self.bounds - self.radius))
        return list(get_parts(room.difference(unary_union(blocked))))

    def connected(self, a, b):
        start, goal = Point(a[:2]), Point(b[:2])
        return any(part.covers(start) and part.covers(goal) for part in self.base_components)

    def box_hits(self, center, angle, half, margin=0.0002):
        """Separating axis theorem against all observed collision objects."""
        axes = rotation(angle)
        delta = self.centers - center
        projections = np.abs(delta @ axes)
        cross = np.abs(np.einsum("ij,njk->nik", axes.T, self.axes))
        radii = half + np.einsum("nij,nj->ni", cross, self.half)
        overlap_a = np.all(projections <= radii + margin, axis=1)
        projections_b = np.abs(np.einsum("ni,nij->nj", delta, self.axes))
        radii_b = self.half + np.einsum("nji,j->ni", cross, half)
        return overlap_a & np.all(projections_b <= radii_b + margin, axis=1)

    def box_in_room(self, center, angle, half, margin=0.0002):
        extent = np.abs(rotation(angle)) @ half
        return np.all(center - extent > margin) and np.all(center + extent < self.bounds - margin)

    def carried_box(self, q):
        offset, angle, half = self.relative
        center = q[:2] + rotation(q[2]) @ (offset + np.array([q[3] + self.gripper[0] / 2, 0]))
        return center, wrap(q[2] + angle), half

    def collision(self, q, margin=0.0002):
        """Check physical collision plus an optional extra planning clearance."""
        if np.any(q[:2] < self.radius + margin) or np.any(q[:2] > self.bounds - self.radius - margin):
            return True
        local = np.einsum("ni,nij->nj", q[:2] - self.centers, self.axes)
        nearest = np.maximum(np.abs(local) - self.half, 0)
        if np.any(np.sum(nearest * nearest, axis=1) <= (self.radius + margin) ** 2):
            return True
        heading = rotation(q[2])[:, 0]
        boxes = [
            (q[:2] + heading * q[3], q[2], self.gripper / 2),
            (q[:2] + heading * q[3] / 2, q[2], np.array([q[3] / 2, self.gripper[0] / 4])),
        ]
        if self.held:
            boxes.append(self.carried_box(q))
        for center, angle, half in boxes:
            if not self.box_in_room(center, angle, half, margin) or np.any(self.box_hits(center, angle, half, margin)):
                return True
        return False

    def suction_names(self, q):
        center = q[:2] + rotation(q[2])[:, 0] * (q[3] + 1.5 * self.gripper[0])
        return {self.names[i] for i in np.flatnonzero(self.box_hits(center, q[2], self.gripper / 2, margin=0))}
