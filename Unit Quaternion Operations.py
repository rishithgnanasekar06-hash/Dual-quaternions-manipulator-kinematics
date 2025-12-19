import math

class Quaternion:
    def __init__(self, w, x, y, z):
        self.w = w
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Quaternion({self.w:.4f}, {self.x:.4f}, {self.y:.4f}, {self.z:.4f})"

    def __add__(self, other):
        return Quaternion(self.w + other.w, self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Quaternion(self.w - other.w, self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        """Quaternion multiplication."""
        w = self.w * other.w - self.x * other.x - self.y * other.y - self.z * other.z
        x = self.w * other.x + self.x * other.w + self.y * other.z - self.z * other.y
        y = self.w * other.y - self.x * other.z + self.y * other.w + self.z * other.x
        z = self.w * other.z + self.x * other.y - self.y * other.x + self.z * other.w
        return Quaternion(w, x, y, z)

    def conjugate(self):
        """Return the conjugate of the quaternion."""
        return Quaternion(self.w, -self.x, -self.y, -self.z)

    def norm(self):
        """Return the norm (magnitude) of the quaternion."""
        return round(math.sqrt(self.w**2 + self.x**2 + self.y**2 + self.z**2), 4)

    def normalize(self):
        """Return the normalized quaternion."""
        n = self.norm()
        if n == 0:
            raise ValueError("Cannot normalize a quaternion with zero norm.")
        return Quaternion(self.w / n, self.x / n, self.y / n, self.z / n)

    def inverse(self):
        """Return the inverse of the quaternion."""
        n = self.norm()
        if n == 0:
            raise ValueError("Cannot invert a quaternion with zero norm.")
        conjugate = self.conjugate()
        return Quaternion(conjugate.w / n**2, conjugate.x / n**2, conjugate.y / n**2, conjugate.z / n**2)

# Example usage
q1 = Quaternion(0, 0.4879 , 0.4879 , 0)
q2 = Quaternion( 0.7071 , 0 , 0 , -0.7071)


# Multiplication
print("q1 * q2:", q1 * q2)

# Conjugate
#print("Conjugate of q1:", q1.conjugate())

# Norm
#print("Norm of q1:", q1.norm())

# Normalized quaternion
#print("Normalized q1:", q1.normalize())

# Inverse
#print("Inverse of q1:", q1.inverse())
