
[
    {
        "id": "tab_sensor_81",
        "type": "tab",
        "label": "8.1 Sensor Data Processing",
        "disabled": false,
        "info": "Simulated sensor data, validation and temperature alarm"
    },
    {
        "id": "inject_sensor_81",
        "type": "inject",
        "z": "tab_sensor_81",
        "name": "Generate every 5 seconds",
        "props": [
            {
                "p": "payload"
            }
        ],
        "repeat": "5",
        "crontab": "",
        "once": true,
        "onceDelay": "1",
        "topic": "simulated_sensor",
        "payload": "simulate",
        "payloadType": "str",
        "x": 180,
        "y": 140,
        "wires": [
            [
                "function_simulate_81"
            ]
        ]
    },
    {
        "id": "function_simulate_81",
        "type": "function",
        "z": "tab_sensor_81",
        "name": "1. Simulate Sensor JSON",
        "func": "let counter = context.get('counter') || 0;\ncounter++;\ncontext.set('counter', counter);\n\nmsg.payload = {\n    temperature: Number((Math.random() * 40 + 10).toFixed(2)),\n    humidity: Number((Math.random() * 80 + 20).toFixed(2)),\n    battery: Math.floor(Math.random() * 101),\n    counter: counter,\n    timestamp: new Date().toISOString()\n};\n\nreturn msg;",
        "outputs": 1,
        "timeout": 0,
        "noerr": 0,
        "initialize": "",
        "finalize": "",
        "libs": [],
        "x": 440,
        "y": 140,
        "wires": [
            [
                "function_validate_81"
            ]
        ]
    },
    {
        "id": "function_validate_81",
        "type": "function",
        "z": "tab_sensor_81",
        "name": "2. Validate & Check Alarm",
        "func": "const data = msg.payload;\nconst threshold = 30;\n\nlet errors = [];\n\nif (typeof data.temperature !== 'number' || !Number.isFinite(data.temperature) || data.temperature < -40 || data.temperature > 85) {\n    errors.push('Invalid temperature');\n}\n\nif (typeof data.humidity !== 'number' || !Number.isFinite(data.humidity) || data.humidity < 0 || data.humidity > 100) {\n    errors.push('Invalid humidity');\n}\n\nif (!Number.isInteger(data.battery) || data.battery < 0 || data.battery > 100) {\n    errors.push('Invalid battery');\n}\n\nconst valid = errors.length === 0;\nconst alarm = valid && data.temperature >= threshold;\n\nmsg.payload = {\n    sensor_data: data,\n    valid: valid,\n    errors: errors,\n    alarm: alarm,\n    alarm_threshold: threshold,\n    status: !valid ? 'INVALID DATA' : alarm ? 'HIGH TEMPERATURE ALARM' : 'NORMAL'\n};\n\nreturn msg;",
        "outputs": 1,
        "timeout": 0,
        "noerr": 0,
        "initialize": "",
        "finalize": "",
        "libs": [],
        "x": 730,
        "y": 140,
        "wires": [
            [
                "debug_sensor_81"
            ]
        ]
    },
    {
        "id": "debug_sensor_81",
        "type": "debug",
        "z": "tab_sensor_81",
        "name": "3. Processed Sensor Output",
        "active": true,
        "tosidebar": true,
        "console": false,
        "tostatus": false,
        "complete": "payload",
        "targetType": "msg",
        "statusVal": "",
        "statusType": "auto",
        "x": 1010,
        "y": 140,
        "wires": []
    }
]
