import sys
import itertools

from crossword import *


class CrosswordCreator():

    def __init__(self, crossword):
        """
        Create new CSP crossword generate.
        """
        self.crossword = crossword
        self.domains = {
            var: self.crossword.words.copy()
            for var in self.crossword.variables
        }

    def letter_grid(self, assignment):
        """
        Return 2D array representing a given assignment.
        """
        letters = [
            [None for _ in range(self.crossword.width)]
            for _ in range(self.crossword.height)
        ]
        for variable, word in assignment.items():
            direction = variable.direction
            for k in range(len(word)):
                i = variable.i + (k if direction == Variable.DOWN else 0)
                j = variable.j + (k if direction == Variable.ACROSS else 0)
                letters[i][j] = word[k]
        return letters

    def print(self, assignment):
        """
        Print crossword assignment to the terminal.
        """
        letters = self.letter_grid(assignment)
        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                if self.crossword.structure[i][j]:
                    print(letters[i][j] or " ", end="")
                else:
                    print("█", end="")
            print()

    def save(self, assignment, filename):
        """
        Save crossword assignment to an image file.
        """
        from PIL import Image, ImageDraw, ImageFont
        cell_size = 100
        cell_border = 2
        interior_size = cell_size - 2 * cell_border
        letters = self.letter_grid(assignment)

        # Create a blank canvas
        img = Image.new(
            "RGBA",
            (self.crossword.width * cell_size,
             self.crossword.height * cell_size),
            "black"
        )
        font = ImageFont.truetype("assets/fonts/OpenSans-Regular.ttf", 80)
        draw = ImageDraw.Draw(img)

        for i in range(self.crossword.height):
            for j in range(self.crossword.width):

                rect = [
                    (j * cell_size + cell_border,
                     i * cell_size + cell_border),
                    ((j + 1) * cell_size - cell_border,
                     (i + 1) * cell_size - cell_border)
                ]
                if self.crossword.structure[i][j]:
                    draw.rectangle(rect, fill="white")
                    if letters[i][j]:
                        _, _, w, h = draw.textbbox((0, 0), letters[i][j], font=font)
                        draw.text(
                            (rect[0][0] + ((interior_size - w) / 2),
                             rect[0][1] + ((interior_size - h) / 2) - 10),
                            letters[i][j], fill="black", font=font
                        )

        img.save(filename)

    def solve(self):
        """
        Enforce node and arc consistency, and then solve the CSP.
        """
        self.enforce_node_consistency()
        self.ac3()
        return self.backtrack(dict())

    def enforce_node_consistency(self):
        """
        Update `self.domains` such that each variable is node-consistent.
        (Remove any values that are inconsistent with a variable's unary
         constraints; in this case, the length of the word.)
        """
        for var, words in self.domains.items():
            _len = var.length
            new_words = set()
            for w in words:
                if len(w) == _len:
                    new_words.add(w)
            self.domains[var] = new_words 
        return

    def revise(self, x, y):
        """
        Make variable `x` arc consistent with variable `y`.
        To do so, remove values from `self.domains[x]` for which there is no
        possible corresponding value for `y` in `self.domains[y]`.

        Return True if a revision was made to the domain of `x`; return
        False if no revision was made.
        """
        to_remove = set()
        # make dict to store chars consistency
        char_found = {}
        # find the char where overlap occurs from x y overlap
        overlap_index_x, overlap_index_y = self.crossword.overlaps[x, y]
        # loop through x domain of words !!!!!!!!!!!!!MIGHT BE AN ISSUE HERE AND NEED TO COPY X, Y
        for wx in self.domains.get(x):
            # get the overlap index char from the current word
            cx = wx[overlap_index_x] 
            # !!!!!!!!!!!!!! edge case if word is too short (index not found.) But probably cleared by the enforce_consistency function
            # check if char is already consistent from dict
            # if yes continue (already tested char before)
            if char_found.get(cx) == 1:  # Searched before and found
                continue
            if char_found.get(cx) == -1:  # Searched before but not found
                to_remove.add(wx)
                continue
            
            # if no then loop through each word in y domain
            for wy in self.domains.get(y):
                # if overlap index char from y word is same as x then break loop, and set overlap char as true on dict
                cy = wy[overlap_index_y]
                if cy == cx:
                    char_found[cx] = 1
                    break
                continue
                # if not then continue to next y word
                
            # if char in dict is still not found, remove x word from x domain set revised to true set char as false
            if char_found.get(cx) != 1:
                to_remove.add(wx)
                char_found[cx] = -1
            # otherwise if not means we found it and marked it true.
        # continue throug all x words
        
        # Done collecting the bad words. Now remove them.
        if to_remove:
            self.domains[x] = self.domains.get(x) - to_remove
            return True
        
        return False

    def ac3(self, arcs=None):
        """
        Update `self.domains` such that each variable is arc consistent.
        If `arcs` is None, begin with initial list of all arcs in the problem.
        Otherwise, use `arcs` as the initial list of arcs to make consistent.

        Return True if arc consistency is enforced and no domains are empty;
        return False if one or more domains end up empty.
        """
        self.enforce_node_consistency()
        if arcs is None:
            _arcs = []
            for X in self.crossword.variables:
                for Y in self.crossword.neighbors(X):
                    _arcs.append((X, Y))
            expand_arcs = True
        else:
            _arcs = arcs.copy()
            expand_arcs = False

        while len(_arcs) > 0:
            (X, Y) = _arcs.pop(0)
            if self.revise(X, Y):
                if not self.domains.get(X):
                    return False
                # We only expand the arcs (full ac3) if the user did not provide his own arcs.
                if expand_arcs: 
                    for Z in self.crossword.neighbors(X) - {Y}:
                        _arcs.append((Z, X))
        return True

    def assignment_complete(self, assignment):
        """
        Return True if `assignment` is complete (i.e., assigns a value to each
        crossword variable); return False otherwise.
        """
        for var in self.crossword.variables:
            if var not in assignment or not assignment[var]:
                return False
        return True

    def consistent(self, assignment):
        # Check for duplicate words
        if len(set(assignment.values())) != len(assignment):
            return False

        # Check word lengths
        for var, word in assignment.items():
            if len(word) != var.length:
                return False

        # Check overlaps only once per pair (itertools is really nice. SHould look more into it for iterating efficiently)
        for var1, var2 in itertools.combinations(assignment, 2):
            overlap = self.crossword.overlaps[var1, var2]
            if overlap:
                i, j = overlap
                word1 = assignment[var1]
                word2 = assignment[var2]
                if word1 and word2:
                    if word1[i] != word2[j]:
                        return False
        return True

    def order_domain_values(self, var, assignment):
        """
        Return a list of values in the domain of `var`, in order by
        the number of values they rule out for neighboring variables.
        The first value in the list, for example, should be the one
        that rules out the fewest values among the neighbors of `var`.
        """
        neighbors = self.crossword.neighbors(var)
        dct = {}
        # for word in domain of var
        for w1 in self.domains.get(var):
            count = 0  # count = 0
            for var2 in neighbors:  # for every neighbour of var
                if var2 in assignment:  # if neighbour is assigned, continue
                    continue
                overlap = self.crossword.overlaps[var, var2]  # get overlap between the vars
                if overlap is None:
                    continue
                i1, i2 = overlap
                for w2 in self.domains.get(var2):
                    if w1[i1] != w2[i2]:  # if the word conflicts with the orig var word
                        count += 1  # if yes then add one to count
            dct[w1] = count  # assign the value of dict[word] as count
        # all words have a value in dict now.
        words = sorted(dct, key=lambda word: dct[word])  # sort the words by the count ascending
        return words

    def select_unassigned_variable(self, assignment):
        """
        Return an unassigned variable not already part of `assignment`.
        Choose the variable with the minimum number of remaining values
        in its domain. If there is a tie, choose the variable with the highest
        degree. If there is a tie, any of the tied variables are acceptable
        return values.
        """
        unassigned_vars = self.crossword.variables - set(assignment.keys())
        unassigned_vars = min(list(unassigned_vars), key=lambda var: len(self.domains.get(var)))
        return unassigned_vars

    def backtrack(self, assignment):
        """
        Using Backtracking Search, take as input a partial assignment for the
        crossword and return a complete assignment if possible to do so.

        `assignment` is a mapping from variables (keys) to words (values).

        If no assignment is possible, return None.
        """
        if self.assignment_complete(assignment):
            return assignment
        var = self.select_unassigned_variable(assignment)
        for value in self.order_domain_values(var, assignment):
            assignment[var] = value
            self.ac3(arcs=list((y, var) for y in self.crossword.neighbors(var)))
            if self.consistent(assignment):
                result = self.backtrack(assignment)
                if result:
                    return result
                assignment.pop(var, None)
        return None


def main():
    
    # Check usage
    if len(sys.argv) not in [3, 4]:
        sys.exit("Usage: python generate.py structure words [output]")

    # Parse command-line arguments
    structure = sys.argv[1]
    words = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) == 4 else None

    # Generate crossword
    crossword = Crossword(structure, words)
    creator = CrosswordCreator(crossword)
    assignment = creator.solve()

    # Print result
    if assignment is None:
        print("No solution.")
    else:
        creator.print(assignment)
        if output:
            creator.save(assignment, output)


if __name__ == "__main__":
    main()