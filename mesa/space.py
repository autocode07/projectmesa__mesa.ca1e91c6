'''
Mesa Space Module
=================================

Objects used to add a spatial component to a model.

Grid: base grid, a simple list-of-lists.
SingleGrid: grid which strictly enforces one object per cell.
MultiGrid: extension to Grid where each cell is a set of objects.

'''
# Instruction for PyLint to suppress variable name errors, since we have a
# good reason to use one-character variable names for x and y.
# pylint: disable=invalid-name

import itertools
import random


RANDOM = -1

X = 0
Y = 1


class Grid(object):
    """
    Base class for a square grid.

    Grid cells are indexed by [y][x], where [0][0] is assumed to be -- top-left
    and [height-1][width-1] is the bottom-right. If a grid is toroidal, the top
    and bottom, and left and right, edges wrap to each other

    Properties:
        width, height: The grid's width and height.
        torus: Boolean which determines whether to treat the grid as a torus.

        grid: Internal list-of-lists which holds the grid cells themselves.
        default_val: Lambda function to populate each grid cell with None.

    Methods:
        get_neighbors: Returns the objects surrounding a given cell.
        get_neighborhood: Returns the cells surrounding a given cell.
        get_cell_list_contents: Returns the contents of a list of cells
            ((x,y) tuples)
    """
    default_val = lambda s: None


    class CoordIter:
        """
        An iterator that returns the coordinates of a cell along with its
        contents.
        """

        def __init__(self, grid):
            """TODO: Implement this function"""
            self.grid = grid
            self.x = 0
            self.y = 0

        def __iter__(self):
            """TODO: Implement this function"""
            return self

        def __next__(self):
            """TODO: Implement this function"""
            if self.y >= self.grid.height:
                raise StopIteration
            
            coord = (self.x, self.y)
            content = self.grid.grid[self.y][self.x]
            
            self.x += 1
            if self.x >= self.grid.width:
                self.x = 0
                self.y += 1
            
            return coord, content

    def __init__(self, height, width, torus):
        """
        Create a new grid.

        Args:
            height, width: The height and width of the grid
            torus: Boolean whether the grid wraps or not.
        """
        """TODO: Implement this function"""
        self.height = height
        self.width = width
        self.torus = torus
        self.grid = [[self.default_val() for _ in range(width)] for _ in range(height)]

    def __getitem__(self, index):
        """TODO: Implement this function"""
        return self.grid[index]

    def __iter__(self):
        """TODO: Implement this function"""
        for row in self.grid:
            for cell in row:
                yield cell

    def coord_iter(self):
        """
        An iterator that returns coordinates as well as cell contents.
        """
        """TODO: Implement this function"""
        return self.CoordIter(self)

    def neighbor_iter(self, x, y, moore=True, torus=False):
        """
        Iterate over our neighbors.
        """
        """TODO: Implement this function"""
        neighborhood = self.get_neighborhood(x, y, moore, include_center=False, radius=1)
        for coord in neighborhood:
            if not self.out_of_bounds(coord[0], coord[1]) or torus:
                yield coord

    def get_neighborhood(self, x, y, moore, include_center=False, radius=1):
        """
        Return a list of cells that are in the
        neighborhood of a certain point.

        Args:
            x, y: Coordinates for the neighborhood to get.
            moore: If True, return Moore neighborhood
                        (including diagonals)
                   If False, return Von Neumann neighborhood
                        (exclude diagonals)
            include_center: If True, return the (x, y) cell as well.
                            Otherwise, return surrounding cells only.
            radius: radius, in cells, of neighborhood to get.

        Returns:
            A list of coordinate tuples representing the neighborhood;
                With radius 1, at most 9 if
                Moore, 5 if Von Neumann
                (8 and 4 if not including the center).
        """
        """TODO: Implement this function"""
        neighborhood = []
        
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                if dx == 0 and dy == 0 and not include_center:
                    continue
                
                if not moore and abs(dx) + abs(dy) > radius:
                    continue
                
                nx, ny = x + dx, y + dy
                
                if self.torus:
                    nx = self.torus_adj(nx, self.width)
                    ny = self.torus_adj(ny, self.height)
                
                if not self.out_of_bounds(nx, ny):
                    neighborhood.append((nx, ny))
        
        return neighborhood

    def get_neighbors(self, x, y, moore, include_center=False, radius=1):
        """
        Return a list of neighbors to a certain point.

        Args:
            x, y: Coordinates for the neighborhood to get.
            moore: If True, return Moore neighborhood
                    (including diagonals)
                   If False, return Von Neumann neighborhood
                     (exclude diagonals)
            include_center: If True, return the (x, y) cell as well.
                            Otherwise,
                            return surrounding cells only.
            radius: radius, in cells, of neighborhood to get.

        Returns:
            A list of non-None objects in the given neighborhood;
            at most 9 if Moore, 5 if Von-Neumann
            (8 and 4 if not including the center).
        """
        """TODO: Implement this function"""
        neighbors = []
        neighborhood = self.get_neighborhood(x, y, moore, include_center, radius)
        
        for coord in neighborhood:
            self._add_members(neighbors, coord[0], coord[1])
        
        return [n for n in neighbors if n is not None]

    def torus_adj(self, coord, dim_len):
        """
        Convert coordinate, handling torus looping.
        """
        """TODO: Implement this function"""
        return coord % dim_len

    def out_of_bounds(self, x, y):
        """
        Is point x, y off the grid?
        """
        """TODO: Implement this function"""
        return x < 0 or x >= self.width or y < 0 or y >= self.height

    def get_cell_list_contents(self, cell_list):
        """
        Args:
            cell_list: Array-like of (x, y) tuples

        Returns:
            A list of the contents of the cells identified in cell_list
        """
        """TODO: Implement this function"""
        contents = []
        for x, y in cell_list:
            self._add_members(contents, x, y)
        return contents

    def move_agent(self, agent, pos):
        """
        Move an agent from its current position to a new position.

        Args:
            agent: Agent object to move. Assumed to have its current location
                   stored in a 'pos' tuple.
            pos: Tuple of new position to move the agent to.
        """
        """TODO: Implement this function"""
        self._remove_agent(agent.pos, agent)
        self._place_agent(pos, agent)
        agent.pos = pos

    def place_agent(self, agent, pos):
        """
        Position an agent on the grid, and set its pos variable.
        """
        """TODO: Implement this function"""
        self._place_agent(pos, agent)
        agent.pos = pos

    def _place_agent(self, coords, agent):
        """
        Place the agent at the correct location.
        """
        """TODO: Implement this function"""
        x, y = coords
        self.grid[y][x] = agent

    def _remove_agent(self, coords, agent):
        """
        Remove the agent from the given location.
        """
        """TODO: Implement this function"""
        x, y = coords
        self.grid[y][x] = self.default_val()

    def _add_members(self, target_list, x, y):
        """
        Helper method to append the contents of a cell to the given list.
        Override for other grid types.
        """
        """TODO: Implement this function"""
        cell_content = self.grid[y][x]
        if cell_content is not None:
            target_list.append(cell_content)

    def is_cell_empty(self, coords):
        """TODO: Implement this function"""
        x, y = coords
        return self.grid[y][x] is None


class SingleGrid(Grid):
    '''
    Grid where each cell contains exactly at most one object.
    '''

    def __init__(self, height, width, torus):
        '''
        Create a new single-item grid.

        Args:
            height, width: The height and width of the grid
            torus: Boolean whether the grid wraps or not.
        '''
        super().__init__(height, width, torus)
        # Add all cells to the empties list.
        self.empties = list(itertools.product(
                            *(range(self.width), range(self.height))))

    def move_to_empty(self, agent):
        """
        Moves agent to a random empty cell, vacating agent's old cell.
        """
        coords = agent.pos
        new_coords = self.find_empty()
        if new_coords is None:
            raise Exception("ERROR: No empty cells")
        else:
            self._place_agent(new_coords, agent)
            agent.pos = new_coords
            self._remove_agent(coords, agent)

    def find_empty(self):
        '''
        Pick a random empty cell.
        '''
        if self.exists_empty_cells():
            coords = random.choice(self.empties)
            return coords
        else:
            return None

    def exists_empty_cells(self):
        """
        Return True if any cells empty else False.
        """
        return len(self.empties) > 0

    def position_agent(self, agent, x=RANDOM, y=RANDOM):
        """
        Position an agent on the grid.
        This is used when first placing agents! Use 'move_to_empty()'
        when you want agents to jump to an empty cell.
        Use 'swap_pos()' to swap agents positions.
        If x or y are positive, they are used, but if RANDOM,
        we get a random position.
        Ensure this random position is not occupied (in Grid).
        """
        if x == RANDOM or y == RANDOM:
            coords = self.find_empty()
            if coords is None:
                raise Exception("ERROR: Grid full")
        else:
            coords = (x, y)
        agent.pos = coords
        self._place_agent(coords, agent)

    def _place_agent(self, coords, agent):
        if self.is_cell_empty(coords):
            super()._place_agent(coords, agent)
            self.empties.remove(coords)
        else:
            raise Exception("Cell not empty")

    def _remove_agent(self, coords, agent):
        super()._remove_agent(coords, agent)
        self.empties.append(coords)


class MultiGrid(Grid):
    '''
    Grid where each cell can contain more than one object.

    Grid cells are indexed by [y][x], where [0][0] is assumed to be -- top-left
    and [height-1][width-1] is the bottom-right. If a grid is toroidal, the top
    and bottom, and left and right, edges wrap to each other.

    Each grid cell holds a set object.

    Properties:
        width, height: The grid's width and height.

        torus: Boolean which determines whether to treat the grid as a torus.

        grid: Internal list-of-lists which holds the grid cells themselves.
        default_val: Lambda function to populate grid cells with an empty set.

    Methods:
        get_neighbors: Returns the objects surrounding a given cell.
    '''

    default_val = lambda s: set()

    def _place_agent(self, coords, agent):
        '''
        Place the agent at the correct location.
        '''
        x, y = coords
        self.grid[y][x].add(agent)

    def _remove_agent(self, coords, agent):
        '''
        Remove the agent from the given location.
        '''
        x, y = coords
        self.grid[y][x].remove(agent)

    def _add_members(self, target_list, x, y):
        '''
        Helper method to add all objects in the given cell to the target_list.
        '''
        for a in self.grid[y][x]:
            target_list.append(a)
