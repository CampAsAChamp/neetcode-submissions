class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Pair each car's position with its speed
        pair = [(pos, speed) for pos, speed in zip(position, speed)]

        # Sort descending so we process cars closest to target first
        pair.sort(reverse=True)

        stack = []
        for pos, speed in pair:  # Reverse Sorted Order
            # Calculate the time to reach the target
            time_to_target = (target - pos) / speed
            stack.append(time_to_target)

            # If the new car's time is less than or equal to the previous time, it would merge with that car/fleet, so we can group them and pop it from the stack
            # Need the stack to have at least 2 items in order for us to compare the two
            if len(stack) >= 2:
                current_car_time = stack[-1]
                fleet_ahead_time = stack[-2]

                if current_car_time <= fleet_ahead_time:
                    stack.pop()

        return len(stack)