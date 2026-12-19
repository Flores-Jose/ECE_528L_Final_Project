# Raspberry Pi application

The application keeps camera, detection, GPS, navigation, MSP432 communication,
and delivery policy behind small interfaces. Use `--mock` before connecting any
actuator.

```bash
sudo apt update
sudo apt install -y python3-picamera2 python3-venv can-utils
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -e '.[dronecan,test]'
cp config/robot.example.yaml config/robot.yaml
disaster-robot --config config/robot.yaml --mock --max-frames 20
pytest
```

Custom weights are required: the standard COCO model has squirrel but does not
provide dedicated duck, fish, and turtle classes as a complete four-class set.
Place trained weights outside Git (for example `models/wildlife-best.pt`) and set
`detector.weights`. Class names embedded in the weights must match the configured
lowercase target labels.

For hardware setup, see [the integration checklist](../docs/HARDWARE_CONFIGURATION.md).
