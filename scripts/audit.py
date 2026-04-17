import json
import csv
import subprocess
import datetime

def get_services():
	result = subprocess.run(
		["systemctl", "list-units", "--type=service", "--state=running"], capture_output=True, text =True
	)
	return result.stdout

def get_open_ports():
	result = subprocess.run(
		["ss", "-tlnpp"],
		capture_output=True, text=True
	)
	return result.stdout

def main():
	date = datetime.datetime.now().isoformat()
	data = {
	"date": date,
	"services": get_services(),
	"ports": get_open_ports()
	}
	with open("audit.json", "w") as f :
		json.dump(data, f, indent=4)
	print("Audit terminé !")

main()
