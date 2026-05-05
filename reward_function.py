import math


class Reward:
    """Reward avanzado basado en racing line para DeepRacer.

    Esta versión está preparada para trabajar con puntos en formato:
    [x, y, speed_objetivo, tiempo_desde_punto_anterior].

    Nota de estrategia actual:
    - Se asume entrenamiento conservador a 0.6 m/s.
    - La estructura ya está lista para migrar a velocidades variables por tramo.
    """

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.first_racingpoint_index = None

        self.config = {
            "min_reward": 1e-3,
            "line_weight": 0.40,
            "speed_weight": 0.15,
            "heading_weight": 0.20,
            "pace_weight": 0.20,
            "progress_weight": 0.05,
            "max_distance_ratio": 0.50,
            "heading_tolerance_deg": 25.0,
            "steering_soft_limit": 20.0,
            "steering_hard_limit": 30.0,
            "expected_lap_time_s": 33.0,
            "hard_penalty_factor": 0.6,
        }

        self.racing_line = self._build_racing_line()
        self.total_optimal_time = sum(point[3] for point in self.racing_line)

    @staticmethod
    def _distance(point_a, point_b):
        """Calcula distancia euclidiana entre dos puntos 2D."""
        return math.hypot(point_a[0] - point_b[0], point_a[1] - point_b[1])

    def _build_racing_line(self):
        """Construye la racing line en formato [x, y, speed, time].

        - `speed` se deja en 0.6 m/s para entrenamiento conservador.
        - `time` se calcula como distancia entre puntos / speed.
        """
        racing_line_xy = [
            [2.88738855, 0.72646774], [3.16759122, 0.70478649],
            [3.45517317, 0.69217863], [3.75325158, 0.68581005],
            [4.07281434, 0.68360819], [4.50000223, 0.68376092],
            [4.54999507, 0.68377879], [5.11738115, 0.69080411],
            [5.44798256, 0.71123220], [5.71126558, 0.74223470],
            [5.94137211, 0.78496462], [6.14912710, 0.84078035],
            [6.33675893, 0.91066736], [6.50351669, 0.99483994],
            [6.64762588, 1.09336367], [6.76714849, 1.20640158],
            [6.85790417, 1.33508669], [6.92193762, 1.47646609],
            [6.96026824, 1.62797346], [6.96689958, 1.78880720],
            [6.92976742, 1.95515434], [6.85379617, 2.11910271],
            [6.72693273, 2.26841633], [6.56582731, 2.39790650],
            [6.38075512, 2.50632652], [6.18037171, 2.59602650],
            [5.97126499, 2.67207187], [5.75829177, 2.74110301],
            [5.55841177, 2.81013238], [5.36004947, 2.88360578],
            [5.16333131, 2.96218803], [4.96844903, 3.04682634],
            [4.77552032, 3.13832543], [4.58462440, 3.23745280],
            [4.39562481, 3.34419701], [4.20825035, 3.45789343],
            [4.02216522, 3.57740375], [3.83712807, 3.70184192],
            [3.68186141, 3.80970389], [3.52529227, 3.91179837],
            [3.36674073, 4.00606413], [3.20532486, 4.09041474],
            [3.04012520, 4.16335643], [2.87024421, 4.22393077],
            [2.69486335, 4.27162279], [2.51319321, 4.30602365],
            [2.32452568, 4.32672382], [2.12696309, 4.33080298],
            [1.91810508, 4.31381212], [1.69471913, 4.26740868],
            [1.45416273, 4.17400849], [1.21119005, 4.00653223],
            [1.01922953, 3.74402202], [0.92220549, 3.42050544],
            [0.88926604, 3.10443889], [0.89600747, 2.82076036],
            [0.92404943, 2.56281185], [0.96605253, 2.32460305],
            [1.01802833, 2.11228544], [1.08079017, 1.91512981],
            [1.15513698, 1.73107571], [1.24162317, 1.56014807],
            [1.34112998, 1.40323884], [1.45472589, 1.26109320],
            [1.58653095, 1.13641183], [1.74472608, 1.03228688],
            [1.92655529, 0.94305481], [2.13282228, 0.86779425],
            [2.36411252, 0.80679887], [2.61751276, 0.75992145],
            [2.88738855, 0.72646774],
        ]

        default_speed = 0.6
        racing_line = []
        prev_point = racing_line_xy[-1]
        for point in racing_line_xy:
            segment_distance = self._distance(prev_point, point)
            time_from_prev = segment_distance / default_speed
            racing_line.append([point[0], point[1], default_speed, time_from_prev])
            prev_point = point

        return racing_line

    def _closest_racing_points(self, car_coords):
        """Devuelve índices de los dos puntos de racing line más cercanos al coche."""
        distances = [self._distance([p[0], p[1]], car_coords) for p in self.racing_line]
        first_idx = distances.index(min(distances))
        distances[first_idx] = float("inf")
        second_idx = distances.index(min(distances))
        return first_idx, second_idx

    def _distance_to_racing_line(self, car_coords, idx_a, idx_b):
        """Calcula distancia perpendicular del coche al segmento ideal A-B."""
        point_a = [self.racing_line[idx_a][0], self.racing_line[idx_a][1]]
        point_b = [self.racing_line[idx_b][0], self.racing_line[idx_b][1]]

        ax, ay = point_a
        bx, by = point_b
        cx, cy = car_coords
        abx = bx - ax
        aby = by - ay
        ab_len_sq = abx * abx + aby * aby

        if ab_len_sq == 0.0:
            return self._distance(point_a, car_coords)

        t = ((cx - ax) * abx + (cy - ay) * aby) / ab_len_sq
        t = max(0.0, min(1.0, t))
        proj_x = ax + t * abx
        proj_y = ay + t * aby

        return self._distance([proj_x, proj_y], car_coords)

    @staticmethod
    def _normalize_angle_deg(angle):
        """Normaliza un ángulo en grados al rango [-180, 180]."""
        while angle > 180.0:
            angle -= 360.0
        while angle < -180.0:
            angle += 360.0
        return angle

    def _racing_direction_diff(self, idx_a, idx_b, heading):
        """Diferencia absoluta entre heading del coche y heading ideal del tramo."""
        point_a = self.racing_line[idx_a]
        point_b = self.racing_line[idx_b]
        track_direction = math.degrees(math.atan2(point_b[1] - point_a[1], point_b[0] - point_a[0]))
        diff = self._normalize_angle_deg(track_direction - heading)
        return abs(diff)

    def _indexes_cycled(self, start, end):
        """Devuelve índices recorridos de start a end en circuito cerrado."""
        n_points = len(self.racing_line)
        idx = start
        indexes = [idx]
        while idx != end:
            idx = (idx + 1) % n_points
            indexes.append(idx)
            if len(indexes) > n_points + 1:
                break
        return indexes

    def _projected_lap_time(self, steps, closest_idx):
        """Proyecta tiempo de vuelta en segundos usando progreso implícito por pasos."""
        if self.first_racingpoint_index is None:
            self.first_racingpoint_index = closest_idx
            return self.config["expected_lap_time_s"]

        current_time = max(0.0, (steps - 1) / 15.0)
        traversed = self._indexes_cycled(self.first_racingpoint_index, closest_idx)
        optimal_time_so_far = sum(self.racing_line[i][3] for i in traversed)

        if optimal_time_so_far <= 0.0:
            return self.config["expected_lap_time_s"]

        pace_ratio = current_time / optimal_time_so_far
        return pace_ratio * self.total_optimal_time

    def reward_function(self, params):
        """Calcula reward final combinando línea, heading, ritmo y seguridad."""
        min_reward = self.config["min_reward"]

        if not params.get("all_wheels_on_track", True):
            return float(min_reward)
        if params.get("is_offtrack", False):
            return float(min_reward)
        if params.get("is_reversed", False):
            return float(min_reward)

        car_coords = [params["x"], params["y"]]
        speed = params["speed"]
        heading = params["heading"]
        steering = abs(params["steering_angle"])
        track_width = params["track_width"]
        steps = params["steps"]
        progress = params["progress"]

        closest_idx, second_idx = self._closest_racing_points(car_coords)
        optimal_speed = self.racing_line[closest_idx][2]

        distance = self._distance_to_racing_line(car_coords, closest_idx, second_idx)
        max_distance = max(1e-6, self.config["max_distance_ratio"] * track_width)
        line_reward = max(0.0, 1.0 - (distance / max_distance))

        speed_error = abs(speed - optimal_speed)
        speed_reward = max(0.0, 1.0 - (speed_error / max(0.1, optimal_speed)))

        direction_diff = self._racing_direction_diff(closest_idx, second_idx, heading)
        heading_reward = max(0.0, 1.0 - (direction_diff / self.config["heading_tolerance_deg"]))

        projected_lap_time = self._projected_lap_time(steps, closest_idx)
        pace_reward = max(0.0, min(1.0, self.total_optimal_time / max(1e-6, projected_lap_time)))

        progress_reward = max(0.0, min(1.0, progress / 100.0))

        reward = (
            self.config["line_weight"] * line_reward
            + self.config["speed_weight"] * speed_reward
            + self.config["heading_weight"] * heading_reward
            + self.config["pace_weight"] * pace_reward
            + self.config["progress_weight"] * progress_reward
        )

        if steering > self.config["steering_hard_limit"]:
            reward *= self.config["hard_penalty_factor"]
        elif steering > self.config["steering_soft_limit"]:
            reward *= 0.85

        if direction_diff > 35.0:
            reward *= self.config["hard_penalty_factor"]

        reward = max(min_reward, reward)

        if self.verbose:
            print(
                "idx={}, dist={:.3f}, line={:.3f}, speed={:.3f}, heading={:.3f}, pace={:.3f}, reward={:.4f}".format(
                    closest_idx,
                    distance,
                    line_reward,
                    speed_reward,
                    heading_reward,
                    pace_reward,
                    reward,
                )
            )

        return float(reward)


reward_object = Reward(verbose=False)


def reward_function(params):
    """Función pública que invoca la clase Reward."""
    return reward_object.reward_function(params)
