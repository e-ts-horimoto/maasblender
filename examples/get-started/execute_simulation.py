import json
import time
from pathlib import Path

import httpx


def main() -> None:
    otp_config = Path("otp-config.zip")
    gtfs_maidohaya = Path("gtfs_maidohaya.zip")
    gtfs_kureha = Path("gtfs_kureha.zip")
    gtfs_mizuhashi = Path("gtfs_mizuhashi.zip")
    gtfs_huchu = Path("gtfs_huchu.zip")
    gtfs_yatsuo = Path("gtfs_yatsuo.zip")
    gtfs_horikawaminami = Path("gtfs_horikawaminami.zip")
    gtfs_jojo = Path("gtfs_jojo.zip")
    gtfs_oyama = Path("gtfs_oyama.zip")
    gtfs_yamada = Path("gtfs_yamada.zip")
    gtfs_chitetsubus = Path("gtfs_chitetsubus.zip")
    gtfs_chitetsushinaidensha = Path("gtfs_chitetsushinaidensha.zip")
    gtfs_railway_JR = Path("gtfs_railway_JR.zip")
    gtfs_railway_ainokaze = Path("gtfs_railway_ainokaze.zip")
    gtfs_flex = Path("gtfs_flex.zip")
    gbfs = Path("gbfs.zip")
    settings = Path("broker_setup.json")

    with httpx.Client() as client:
        # 1. Uploads configuration files to the otp planner service
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "otp-config.zip",
                    open(otp_config, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # まいどはや
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_maidohaya.zip",
                    open(gtfs_maidohaya, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 呉羽
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_kureha.zip",
                    open(gtfs_kureha, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 水橋
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_mizuhashi.zip",
                    open(gtfs_mizuhashi, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 婦中
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_huchu.zip",
                    open(gtfs_huchu, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 八尾
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_yatsuo.zip",
                    open(gtfs_yatsuo, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 堀川南
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_horikawaminami.zip",
                    open(gtfs_horikawaminami, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 上条
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_jojo.zip",
                    open(gtfs_jojo, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 大山
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_oyama.zip",
                    open(gtfs_oyama, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 山田
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_yamada.zip",
                    open(gtfs_yamada, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 地鉄バス
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_chitetsubus.zip",
                    open(gtfs_chitetsubus, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 地鉄市内電車
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_chitetsushinaidensha.zip",
                    open(gtfs_chitetsushinaidensha, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # JR
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_railway_JR.zip",
                    open(gtfs_railway_JR, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # あいの風
        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_railway_ainokaze.zip",
                    open(gtfs_railway_ainokaze, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gtfs_flex.zip",
                    open(gtfs_flex, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        response = client.post(
            "http://localhost:3010/upload",
            files={
                "upload_file": (
                    "gbfs.zip",
                    open(gbfs, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 2. Uploads GTFS files to the scheduled simulation service
        # まいどはや
        response = client.post(
            "http://localhost:3001/upload",
            files={
                "upload_file": (
                    "gtfs_maidohaya.zip",
                    open(gtfs_maidohaya, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 呉羽
        response = client.post(
            "http://localhost:3102/upload",
            files={
                "upload_file": (
                    "gtfs_kureha.zip",
                    open(gtfs_kureha, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 水橋
        response = client.post(
            "http://localhost:3103/upload",
            files={
                "upload_file": (
                    "gtfs_mizuhashi.zip",
                    open(gtfs_mizuhashi, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 婦中
        response = client.post(
            "http://localhost:3104/upload",
            files={
                "upload_file": (
                    "gtfs_huchu.zip",
                    open(gtfs_huchu, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 八尾
        response = client.post(
            "http://localhost:3105/upload",
            files={
                "upload_file": (
                    "gtfs_yatsuo.zip",
                    open(gtfs_yatsuo, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 堀川南
        response = client.post(
            "http://localhost:3106/upload",
            files={
                "upload_file": (
                    "gtfs_horikawaminami.zip",
                    open(gtfs_horikawaminami, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 上条
        response = client.post(
            "http://localhost:3107/upload",
            files={
                "upload_file": (
                    "gtfs_jojo.zip",
                    open(gtfs_jojo, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 大山
        response = client.post(
            "http://localhost:3108/upload",
            files={
                "upload_file": (
                    "gtfs_oyama.zip",
                    open(gtfs_oyama, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 山田
        response = client.post(
            "http://localhost:3109/upload",
            files={
                "upload_file": (
                    "gtfs_yamada.zip",
                    open(gtfs_yamada, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 地鉄バス
        response = client.post(
            "http://localhost:3110/upload",
            files={
                "upload_file": (
                    "gtfs_chitetsubus.zip",
                    open(gtfs_chitetsubus, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 地鉄市内電車
        response = client.post(
            "http://localhost:3111/upload",
            files={
                "upload_file": (
                    "gtfs_chitetsushinaidensha.zip",
                    open(gtfs_chitetsushinaidensha, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # JR
        response = client.post(
            "http://localhost:3112/upload",
            files={
                "upload_file": (
                    "gtfs_railway_JR.zip",
                    open(gtfs_railway_JR, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # あいの風
        response = client.post(
            "http://localhost:3113/upload",
            files={
                "upload_file": (
                    "gtfs_railway_ainokaze.zip",
                    open(gtfs_railway_ainokaze, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 3. Uploads GTFS-FLEX files to the ondemand simulation service
        response = client.post(
            "http://localhost:3002/upload",
            files={
                "upload_file": (
                    "gtfs_flex.zip",
                    open(gtfs_flex, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 3-2. Uploads gbfs
        response = client.post(
            "http://localhost:3003/upload",
            files={
                "upload_file": (
                    "gbfs.zip",
                    open(gbfs, "rb"),
                    "application/x-zip-compressed",
                )
            },
            headers={"accept": "application/json"},
        )
        if not response.status_code == 200:
            print(response.text)
            return
        print(response.json())

        # 4. Sets up the broker service with the configuration file
        # Sends a request to `localhost:3000/setup` to configure all services.
        # This step may take a long time and could potentially time out.
        with open(settings, "r", encoding="utf-8") as file:
            data = json.load(file)
        response = client.post(
            "http://localhost:3000/setup",
            json=data,
            headers={"accept": "application/json", "Content-Type": "application/json"},
            timeout=720,
        )
        try:
            print(response.json())
            if response.status_code != 200:
                return
        except:
            print(response.text)
            exit(-1)

        # 5. Starts the broker service
        # Sends a request to `localhost:3000/start` to start the initialization process.
        response = client.post(
            "http://localhost:3000/start", headers={"accept": "application/json"}
        )
        try:
            print(response.json())
        except:
            print(response.text)
            exit(-1)

        # 6. Runs the simulation
        # Sends a request to `localhost:3000/run` with a simulation duration parameter (`until=4320`).
        response = client.post(
            "http://localhost:3000/run",
            params={"until": "1440"},
            headers={"accept": "application/json"},
        )
        try:
            print(response.json())
        except:
            print(response.text)
            exit(-2)

        # 7. Periodically checks the simulation status
        # Polls the broker service every 10 seconds to check if the simulation is still running.
        running = True
        while running:
            time.sleep(10)
            response = client.get(
                "http://localhost:3000/peek", headers={"accept": "application/json"}
            )
            try:
                peek = response.json()
                running = peek["running"]
                next_time = peek["next"]
                if peek["success"]:
                    print("running:", next_time)
                else:
                    print("failed", next_time)
                    exit(-3)
            except:
                print(response.text)

        # 8. Retrieves simulation results after simulation completion
        # Fetches event logs from `localhost:3000/events` and saves them to `output/events.txt`.
        response = client.get("http://localhost:3000/events")
        with open("output/events.txt", "w", encoding="utf-8") as file:
            file.write(response.text)


if __name__ == "__main__":
    main()
