class Node:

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