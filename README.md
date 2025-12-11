# 5G-Enabled Vehicle-to-Vehicle Digital Communication System

## Project Overview
This project implements an intelligent traffic management system using 5G-enabled Vehicle-to-Vehicle (V2V) communication for emergency vehicle priority and traffic coordination.

## Features
- **5G Communication Simulation**: Models realistic 5G network latency and communication ranges
- **V2V Message Exchange**: Implements emergency alerts, traffic updates, and vehicle coordination
- **Intelligent Traffic Management**: Automatic vehicle yielding and traffic flow optimization
- **Real-time Statistics**: Communication coverage and traffic performance metrics
- **Emergency Vehicle Priority**: Advanced yielding algorithms based on distance and urgency

## Files Description

### Core System Files
- `v2v_5g_system.py` - Main 5G V2V communication system with full features
- `emergency_priority.py` - Simplified emergency vehicle priority system
- `simulation.sumocfg` - SUMO simulation configuration file

### SUMO Network Files
- `netconfig.sumocfg` - Network generation configuration
- `network.net.xml` - Generated SUMO network file
- `nodes.nod.xml` - Network nodes definition
- `edges.edg.xml` - Network edges definition
- `routes.rou.xml` - Vehicle routes and types

### Setup Files
- `requirements.txt` - Python dependencies
- `README.md` - This documentation file

## Installation

### Prerequisites
1. **SUMO (Simulation of Urban Mobility)**
   - Download from: https://eclipse.org/sumo/
   - Install and add to system PATH
   - Default installation path: `C:\Program Files (x86)\Eclipse\Sumo\`

2. **Python 3.7+**
   - Download from: https://python.org/

### Setup Steps
1. Clone or download this project
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure SUMO is properly installed and accessible

## Usage

### Running the Full 5G V2V System
```bash
python v2v_5g_system.py
```

### Running Basic Emergency Priority
```bash
python emergency_priority.py
```

### Generating Network (if needed)
```bash
netconvert -c netconfig.sumocfg
```

## System Architecture

### 5G V2V Communication Features
- **Communication Range**: 200m (realistic 5G range)
- **Latency Simulation**: 1-5ms (5G ultra-low latency)
- **Message Types**: Emergency alerts, traffic updates, coordination
- **Priority System**: Emergency vehicles get highest priority

### Traffic Management Algorithms
- **Distance-based Yielding**: Vehicles yield based on proximity to emergency vehicles
- **Color-coded Status**: Visual feedback for vehicle states
- **Intelligent Coordination**: Multi-vehicle traffic flow optimization
- **Real-time Statistics**: Performance monitoring and reporting

## Configuration

### Network Configuration
- **Network Size**: 500m x 500m grid
- **Junctions**: 4 priority junctions
- **Edges**: 8 bidirectional roads
- **Speed Limit**: 13.9 m/s (50 km/h)

### Vehicle Types
- **Regular Cars**: Blue color, standard acceleration
- **Emergency Vehicles**: Red color, higher acceleration and speed

### Communication Parameters
- **5G Range**: 200 meters
- **Update Frequency**: 100ms (10 Hz)
- **Message Priority**: 1-5 scale (1 = highest)

## Troubleshooting

### Common Issues
1. **SUMO Not Found**: Ensure SUMO is installed and in system PATH
2. **File Path Errors**: Update paths in Python files to match your installation
3. **Import Errors**: Install required Python packages using pip
4. **Simulation Crashes**: Check network files are properly generated

### Path Configuration
Update these paths in the Python files if needed:
- SUMO binary path
- Network file paths
- Route file paths

## Performance Metrics

The system tracks:
- Total V2V messages sent
- Emergency alerts broadcasted
- Successful/failed communications
- Communication coverage percentage
- Active vehicle count

## Future Enhancements

Potential improvements:
- Machine learning-based traffic prediction
- Advanced routing algorithms
- Integration with traffic light systems
- Real-world data integration
- Multi-lane coordination
- Weather condition adaptation

## License
This project is for educational and research purposes.

## Contact
For questions or issues, please refer to the project documentation or contact the development team.
