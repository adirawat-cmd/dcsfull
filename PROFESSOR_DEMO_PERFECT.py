import traci
import math

def main():
    print("=" * 70)
    print("🎓 PROFESSOR DEMONSTRATION - EMERGENCY VEHICLE SYSTEM")
    print("=" * 70)
    print("🔵 Blue cars: Normal vehicles (yield when approached)")
    print("🔴 Red ambulance: Emergency vehicle (keeps moving)")
    print("🟡 Blue cars: Turn yellow when yielding, then back to blue")
    print("🚫 NO CARS STOP - everything keeps moving!")
    print("📏 MORE CARS BUT WELL SPACED - perfect for demonstration")
    print("=" * 70)

    # Start SUMO
    traci.start([r"C:\Program Files (x86)\Eclipse\Sumo\bin\sumo-gui.exe", 
                "-c", "simulation.sumocfg", "--start", "--delay", "1000"])

    print("✅ SUMO started!")

    # Load traffic first - more loading time for more cars
    for i in range(500):  # Increased for more cars
        traci.simulationStep()

    # Add ambulance
    traci.vehicle.add("ambulance_1", routeID="emergency_route", typeID="ambulance", depart="now")
    print("🚑 Emergency vehicle added!")

    # Add some manual cars to guarantee more traffic for professor demo
    for i in range(6):  # More manual cars
        try:
            traci.vehicle.add(f"prof_car_{i}", routeID="flow_main", typeID="car", depart="now", departLane="best", departSpeed="max")
        except:
            pass

    print("🎬 PROFESSOR DEMONSTRATION STARTED!")
    print("👀 Watch: Blue cars yield when red ambulance approaches!")
    print("=" * 70)

    step = 0
    lane_changes = 0
    # Track which cars are currently yielding to prevent constant lane changes
    yielding_cars = set()
    car_cooldown = {}  # Track cooldown periods for cars

    while True:
        try:
            traci.simulationStep()

            # Always ensure ambulance exists and keeps moving
            if "ambulance_1" not in traci.vehicle.getIDList():
                traci.vehicle.add("ambulance_1", routeID="emergency_route", typeID="ambulance", depart="now")
                print("🔄 Ambulance re-added!")

            # CRITICAL: KEEP AMBULANCE MOVING AND RED
            if "ambulance_1" in traci.vehicle.getIDList():
                try:
                    # Force ambulance to stay red
                    traci.vehicle.setColor("ambulance_1", (255, 0, 0))  # RED
                    
                    # Keep ambulance moving at max speed
                    traci.vehicle.setSpeed("ambulance_1", -1)  # Max speed
                    
                    # Disable lane changes for ambulance
                    traci.vehicle.setLaneChangeMode("ambulance_1", 0)  # Disable lane changes
                    
                except:
                    pass

            # SMART YIELDING: Blue cars yield when ambulance gets close
            if "ambulance_1" in traci.vehicle.getIDList():
                try:
                    amb_pos = traci.vehicle.getPosition("ambulance_1")
                    amb_road = traci.vehicle.getRoadID("ambulance_1")
                    
                    for veh_id in traci.vehicle.getIDList():
                        if veh_id != "ambulance_1":  # Skip the ambulance
                            try:
                                veh_type = traci.vehicle.getTypeID(veh_id)
                                if veh_type == "car":  # Only blue cars
                                    veh_pos = traci.vehicle.getPosition(veh_id)
                                    veh_road = traci.vehicle.getRoadID(veh_id)
                                    current_lane = traci.vehicle.getLaneIndex(veh_id)
                                    
                                    # Only process cars on the same road as ambulance
                                    if veh_road == amb_road:
                                        # Calculate distance between ambulance and car
                                        distance = math.sqrt((amb_pos[0] - veh_pos[0])**2 + (amb_pos[1] - veh_pos[1])**2)
                                        
                                        # Check if car is in cooldown period
                                        if veh_id in car_cooldown and step < car_cooldown[veh_id]:
                                            continue  # Skip this car during cooldown
                                        
                                        # If ambulance is close (within 60m) and car is not already yielding
                                        if distance < 60 and veh_id not in yielding_cars:
                                            # Car yields: turn yellow and change lane
                                            if current_lane == 1:  # If in right lane, move to left
                                                traci.vehicle.changeLane(veh_id, 0, 3.0)  # Move to left lane
                                            elif current_lane == 0:  # If in left lane, move to right
                                                traci.vehicle.changeLane(veh_id, 1, 3.0)  # Move to right lane
                                            
                                            traci.vehicle.setColor(veh_id, (255, 255, 0))  # Turn YELLOW
                                            traci.vehicle.setSpeed(veh_id, -1)  # Keep moving at max speed
                                            yielding_cars.add(veh_id)  # Mark as yielding
                                            car_cooldown[veh_id] = step + 100  # 100 step cooldown
                                            lane_changes += 1
                                            print(f"🚗 {veh_id} (BLUE CAR) yielding to ambulance! Distance: {distance:.1f}m (Total: {lane_changes})")
                                        
                                        # If ambulance is far away and car is yielding, turn back to blue
                                        elif distance > 100 and veh_id in yielding_cars:
                                            traci.vehicle.setColor(veh_id, (0, 0, 255))  # Back to BLUE
                                            traci.vehicle.setSpeed(veh_id, -1)  # Keep moving
                                            yielding_cars.remove(veh_id)  # Remove from yielding set
                                        
                                        # Ensure all cars keep moving (no stopping)
                                        else:
                                            traci.vehicle.setSpeed(veh_id, -1)  # Max speed
                                            
                            except:
                                pass
                                
                except:
                    pass

            # Clean up cooldown tracking for cars that no longer exist
            existing_cars = set(traci.vehicle.getIDList())
            car_cooldown = {car: cooldown for car, cooldown in car_cooldown.items() if car in existing_cars}
            yielding_cars = yielding_cars.intersection(existing_cars)

            # Status updates
            if step % 200 == 0:
                try:
                    vehicle_count = len(traci.vehicle.getIDList())
                    emergency_count = len([v for v in traci.vehicle.getIDList() if "ambulance" in v])
                    print(f"📊 Step {step}: {vehicle_count} vehicles, {emergency_count} emergency, {lane_changes} yields")
                except:
                    print(f"📊 Step {step}: Simulation running...")

            step += 1

        except KeyboardInterrupt:
            print("\n🛑 Simulation stopped by user")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            break

    try:
        traci.close()
        print("✅ Simulation closed successfully")
    except:
        print("✅ Simulation closed")

if __name__ == "__main__":
    main()
