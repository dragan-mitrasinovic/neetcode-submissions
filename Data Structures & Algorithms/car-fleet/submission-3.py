class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        cars.sort(reverse = True)

        last_car = cars[0]
        fleets = len(cars)
        for car in cars[1:]:
            time_at_finish = (target - car[0]) / car[1]
            last_car_at_finish = (target - last_car[0]) / last_car[1]

            if time_at_finish <= last_car_at_finish:
                fleets -= 1
            else:
                last_car = car
        
        return fleets