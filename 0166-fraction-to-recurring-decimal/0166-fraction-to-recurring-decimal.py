class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:

        if numerator == 0:
            return "0"

        result = []

        # Handle negative sign
        if (numerator < 0) != (denominator < 0):
            result.append("-")

        numerator = abs(numerator)
        denominator = abs(denominator)

        # Integer part
        result.append(str(numerator // denominator))

        remainder = numerator % denominator

        # No decimal part
        if remainder == 0:
            return "".join(result)

        result.append(".")

        # Store remainder and its position
        seen = {}

        while remainder != 0:

            # Repeating remainder found
            if remainder in seen:
                pos = seen[remainder]
                result.insert(pos, "(")
                result.append(")")
                break

            seen[remainder] = len(result)

            remainder *= 10

            digit = remainder // denominator
            result.append(str(digit))

            remainder %= denominator

        return "".join(result)
     
     
      