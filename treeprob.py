"""class Node:

    def __init__(self, name=None, cut=None):
        self.name = name          # Rectangle name (A, B, C...)
        self.cut = cut            # 'H' or 'V' for internal nodes
        self.left = None
        self.right = None
        self.width = 0
        self.height = 0

    # Find a leaf rectangle
    def find(self, name):

        if self.cut is None and self.name == name:
            return self

        if self.left:
            ans = self.left.find(name)
            if ans:
                return ans

        if self.right:
            ans = self.right.find(name)
            if ans:
                return ans

        return None

    # Assign dimensions to a leaf
    def assign(self, w, h):
        self.width = w
        self.height = h

    # Compaction Algorithm
    def compact(self):

        # Leaf node
        if self.cut is None:
            return self.width, self.height

        lw, lh = self.left.compact()
        rw, rh = self.right.compact()

        if self.cut == 'H':
            self.width = max(lw, rw)
            self.height = lh + rh

        elif self.cut == 'V':
            self.width = lw + rw
            self.height = max(lh, rh)

        return self.width, self.height

    # Display Tree
    def display(self, level=0):

        print("    " * level, end="")

        if self.cut:
            print(self.cut)
        else:
            print(self.name)

        if self.left:
            self.left.display(level + 1)

        if self.right:
            self.right.display(level + 1)


# -----------------------------
# Build the textbook slicing tree
# -----------------------------

root = Node(cut='H')

# Left subtree
root.left = Node(cut='V')

root.left.left = Node("A")

root.left.right = Node(cut='H')

root.left.right.left = Node("B")

root.left.right.right = Node(cut='V')

root.left.right.right.left = Node("C")
root.left.right.right.right = Node("D")

# Right subtree
root.right = Node(cut='V')

root.right.left = Node("E")
root.right.right = Node("F")


# -----------------------------
# Display the Tree
# -----------------------------

print("Slicing Tree\n")
root.display()


# -----------------------------
# Assign Dimensions
# (Change these according to your textbook)
# -----------------------------

root.find("A").assign(2, 3)
root.find("B").assign(3, 2)
root.find("C").assign(2, 4)
root.find("D").assign(4, 3)
root.find("E").assign(2, 5)
root.find("F").assign(5, 4)


# -----------------------------
# Perform Compaction
# -----------------------------

width, height = root.compact()

print("\nCompacted Dimensions")
print("--------------------")
print("Width :", width)
print("Height:", height)
"""
class Node:
    def __init__(self, name="", cut_type=None):
        self.name = name
        self.cut_type = cut_type      # 'H' or 'V'
        self.width = 0
        self.height = 0
        self.left = None
        self.right = None
        self.parent = None


class SlicingFloorPlan:

    def __init__(self):
        self.root = None

    # Create initial rectangle
    def create(self, rectangle_name):
        self.root = Node(rectangle_name)

    # Search for a leaf rectangle
    def search(self, node, rectangle_name):

        if node is None:
            return None

        if node.cut_type is None and node.name == rectangle_name:
            return node

        left = self.search(node.left, rectangle_name)
        if left:
            return left

        return self.search(node.right, rectangle_name)

    # Vertical Cut
    # Left child = freshly cut smaller rectangle
    # Right child = remaining rectangle
    def vertical_cut(self, rectangle_name, left_rect, right_rect):

        leaf = self.search(self.root, rectangle_name)

        if leaf is None:
            print("Rectangle not found")
            return

        leaf.cut_type = 'V'
        leaf.name = ""

        leaf.left = Node(left_rect)
        leaf.right = Node(right_rect)

        leaf.left.parent = leaf
        leaf.right.parent = leaf

    # Horizontal Cut
    # Left child = freshly cut lower rectangle
    # Right child = remaining upper rectangle
    def horizontal_cut(self, rectangle_name, bottom_rect, top_rect):

        leaf = self.search(self.root, rectangle_name)

        if leaf is None:
            print("Rectangle not found")
            return

        leaf.cut_type = 'H'
        leaf.name = ""

        leaf.left = Node(bottom_rect)
        leaf.right = Node(top_rect)

        leaf.left.parent = leaf
        leaf.right.parent = leaf

    # Assign dimensions
    def assign_dimensions(self, rectangle, width, height):

        leaf = self.search(self.root, rectangle)

        if leaf is None:
            print("Rectangle not found")
            return

        leaf.width = width
        leaf.height = height

    # Compaction
    def compact(self, node):

        if node is None:
            return (0, 0)

        if node.cut_type is None:
            return (node.width, node.height)

        lw, lh = self.compact(node.left)
        rw, rh = self.compact(node.right)

        # Horizontal Cut
        if node.cut_type == 'H':
            node.width = max(lw, rw)
            node.height = lh + rh

        # Vertical Cut
        elif node.cut_type == 'V':
            node.width = lw + rw
            node.height = max(lh, rh)

        return (node.width, node.height)

    # Display Tree
    def display(self, node, level=0):

        if node is None:
            return

        print("    " * level, end="")

        if node.cut_type is None:
            print(f"{node.name} ({node.width}, {node.height})")
        else:
            print(f"{node.cut_type} ({node.width}, {node.height})")

        self.display(node.left, level + 1)
        self.display(node.right, level + 1)

    # Inorder Traversal
    def inorder(self, node):

        if node is None:
            return

        self.inorder(node.left)

        if node.cut_type:
            print(node.cut_type, end=" ")
        else:
            print(node.name, end=" ")

        self.inorder(node.right)


# ------------------------------------
# Driver Program
# ------------------------------------

floor = SlicingFloorPlan()

# Initial rectangle
floor.create("Root")

# Build textbook slicing tree
floor.horizontal_cut("Root", "LeftPart", "RightPart")

floor.vertical_cut("LeftPart", "A", "Middle")

floor.horizontal_cut("Middle", "B", "Middle2")

floor.vertical_cut("Middle2", "C", "D")

floor.vertical_cut("RightPart", "E", "F")

# Assign dimensions
floor.assign_dimensions("A", 2, 3)
floor.assign_dimensions("B", 3, 2)
floor.assign_dimensions("C", 2, 4)
floor.assign_dimensions("D", 4, 3)
floor.assign_dimensions("E", 2, 5)
floor.assign_dimensions("F", 5, 4)

# Display Tree
print("\nSlicing Tree\n")
floor.display(floor.root)

# Inorder Traversal
print("\nInorder Traversal")
floor.inorder(floor.root)

# Compact Floorplan
width, height = floor.compact(floor.root)

print("\n\nCompacted Dimensions")
print("--------------------")
print("Width :", width)
print("Height:", height)
