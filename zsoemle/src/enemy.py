import pygame, config
#from random import choice
import heapq
from entity import Entity

class Enemy(Entity):
    def __init__(self, x, y):
        Entity.__init__(self, x, y)
        self.dire = None
        self.t_size = None # i don't know what it is
        #self.directions = [(0, -1), (0, 1), (-1, 0), (1, 0)] 
        self.path = []
        self.frame = 0
        self.animation = []
        self.direction = 0
        self.load_animations()


    
    def move(self, map, players):
        if not self.path or (self.x, self.y) == self.path[-1]: 
            player_tile = self.find_nearest_player_tile(players)
            if player_tile:
                self.generate_path_to_tile(player_tile, map)

        if self.path:
            next_tile = self.path.pop(0)
            dx = next_tile[0]
            dy = next_tile[1]
            if dx > self.x:
                self.update_animation(1)  # Right
            elif dx < self.x:
                self.update_animation(3)  # Left
            elif dy > self.y:
                self.update_animation(2)  # Down
            elif dy < self.y:
                self.update_animation(0)  # Up
            self.x, self.y = next_tile


    def find_nearest_player_tile(self, players):
        min_distance = float('inf')
        nearest_tile = None
        for player in players:
            distance = abs(player.x - self.x) + abs(player.y - self.y)
            if distance < min_distance:
                min_distance = distance
                nearest_tile = (player.x, player.y)
        return nearest_tile

    def generate_path_to_tile(self, target_tile, map):
        start = (self.x, self.y)
        target = target_tile
        graph = self.create_graph(map)
        self.path = self.dijkstra(graph, start, target)

    def create_graph(self, map):
        graph = {}
        for row in range(len(map)):
            for col in range(len(map[0])):
                if map[row][col].is_walkable:
                    graph[(col, row)] = self.get_neighbors(col, row, map)
        return graph

    def get_neighbors(self, x, y, map):
        neighbors = []
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new_x, new_y = x + dx, y + dy
            if 0 <= new_x < len(map[0]) and 0 <= new_y < len(map):
                if map[new_y][new_x].is_walkable:
                    neighbors.append((new_x, new_y))
        return neighbors

    def dijkstra(self, graph, start, target):
        distances = {vertex: float('inf') for vertex in graph}
        distances[start] = 0
        priority_queue = [(0, start)]
        while priority_queue:
            current_distance, current_vertex = heapq.heappop(priority_queue)
            if current_distance > distances[current_vertex]:
                continue
            for neighbor in graph[current_vertex]:
                distance = current_distance + 1
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(priority_queue, (distance, neighbor))
        path = []
        current_vertex = target
        while current_vertex != start:
            path.append(current_vertex)
            for neighbor in graph[current_vertex]:
                if distances[neighbor] == distances[current_vertex] - 1:
                    current_vertex = neighbor
                    break
        path.reverse()
        return path

    def check_death():
        pass
    
    def update_animation(self, direction):
        if self.direction != direction:
            self.direction = direction
            self.frame = 0
        else:
            self.frame = (self.frame + 1) % len(self.animation[self.direction])
        
    def load_animations(self):
        front = []
        back = []
        left = []
        right = []
        resize_width = config.SIZE
        resize_height = config.SIZE

        f1 = pygame.image.load('./src/img/enemy/e1f0.png')
        f2 = pygame.image.load('./src/img/enemy/e1f1.png')
        f3 = pygame.image.load('./src/img/enemy/e1f2.png')

        f1 = pygame.transform.scale(f1, (resize_width, resize_height))
        f2 = pygame.transform.scale(f2, (resize_width, resize_height))
        f3 = pygame.transform.scale(f3, (resize_width, resize_height))

        front.append(f1)
        front.append(f2)
        front.append(f3)

        r1 = pygame.image.load('./src/img/enemy/e1r0.png')
        r2 = pygame.image.load('./src/img/enemy/e1r1.png')
        r3 = pygame.image.load('./src/img/enemy/e1r2.png')

        r1 = pygame.transform.scale(r1, (resize_width, resize_height))
        r2 = pygame.transform.scale(r2, (resize_width, resize_height))
        r3 = pygame.transform.scale(r3, (resize_width, resize_height))

        right.append(r1)
        right.append(r2)
        right.append(r3)

        b1 = pygame.image.load('./src/img/enemy/e1b0.png')
        b2 = pygame.image.load('./src/img/enemy/e1b1.png')
        b3 = pygame.image.load('./src/img/enemy/e1b2.png')

        b1 = pygame.transform.scale(b1, (resize_width, resize_height))
        b2 = pygame.transform.scale(b2, (resize_width, resize_height))
        b3 = pygame.transform.scale(b3, (resize_width, resize_height))

        back.append(b1)
        back.append(b2)
        back.append(b3)

        l1 = pygame.image.load('./src/img/enemy/e1l0.png')
        l2 = pygame.image.load('./src/img/enemy/e1l1.png')
        l3 = pygame.image.load('./src/img/enemy/e1l2.png')

        l1 = pygame.transform.scale(l1, (resize_width, resize_height))
        l2 = pygame.transform.scale(l2, (resize_width, resize_height))
        l3 = pygame.transform.scale(l3, (resize_width, resize_height))

        left.append(l1)
        left.append(l2)
        left.append(l3)

        self.animation.append(back)
        self.animation.append(right)
        self.animation.append(front)
        self.animation.append(left)

    def draw(self, surface):
        animation_direction = self.animation[self.direction]
        image = animation_direction[self.frame]
        scaled_image = pygame.transform.scale(image, (config.SIZE, config.SIZE))
        surface.blit(scaled_image, (self.x * config.SIZE, self.y * config.SIZE))