import numpy as np
import time

class LatticeSim:
    """
    Simulates atomic crystallization from liquid to solid.
    Compares 'Random Cooling' vs 'Resonant Field Cooling'.
    """
    def __init__(self, size=20):
        self.size = size
        # Grid represents the metal lattice. 
        # 0 = Void, 1 = Aligned Atom, 2 = Misaligned/Defect, 9 = Impurity
        self.grid = np.zeros((size, size), dtype=int)
        
    def pour_metal(self):
        """Fill the grid with molten (random) state"""
        self.grid = np.random.choice([1, 2, 9], size=(self.size, self.size), p=[0.5, 0.4, 0.1])

    def quench(self, field_coherence):
        """
        Cool the metal.
        field_coherence (0.0 to 1.0): Strength of the aligning field.
        """
        aligned_count = 0
        defect_count = 0
        pushed_impurities = 0

        # Simulate atom-by-atom freezing
        for y in range(self.size):
            for x in range(self.size):
                atom = self.grid[y, x]
                
                if atom == 9: # Impurity
                    # High coherence pushes impurities to the edge (Zone Refining)
                    if np.random.random() < field_coherence:
                        self.grid[y, x] = 1 # Replaced by metal
                        pushed_impurities += 1
                    else:
                        pass # Stays an impurity
                
                elif atom == 2: # Misaligned
                    # Field forces rotation into alignment
                    if np.random.random() < field_coherence:
                        self.grid[y, x] = 1 # Becomes aligned
                        aligned_count += 1
                    else:
                        defect_count += 1
        
        return pushed_impurities, aligned_count, defect_count

    def print_lattice(self):
        # ASCII Visualization
        print("\n--- Lattice Structure Cross-Section ---")
        for y in range(min(10, self.size)):
            row = ""
            for x in range(min(20, self.size)):
                val = self.grid[y, x]
                if val == 1: char = "." # Perfect
                elif val == 2: char = "x" # Defect
                elif val == 9: char = "#" # Impurity
                row += char + " "
            print(row)

if __name__ == "__main__":
    sim = LatticeSim(size=50)
    
    print(">>> TEST 1: Standard Air Cool (No Field)")
    sim.pour_metal()
    imp, align, defect = sim.quench(field_coherence=0.05) # Low coherence
    sim.print_lattice()
    print(f"Defects Remaining: {defect}")
    print(f"Impurities Trapped: {np.sum(sim.grid == 9)}")
    
    print("\n" + "="*40 + "\n")
    
    print(">>> TEST 2: Resonant Harmonic Annealing (Phase-Locked)")
    sim.pour_metal()
    imp, align, defect = sim.quench(field_coherence=0.98) # High coherence
    sim.print_lattice()
    print(f"Defects Corrected: {align}")
    print(f"Impurities Ejected: {imp}")
    print(f"Final Purity Score: {100 * np.sum(sim.grid == 1) / (50*50):.2f}%")
