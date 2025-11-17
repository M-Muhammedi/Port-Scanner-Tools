import socket
from reportlab.pdfgen import canvas


def save_pdf(ip, open_ports, closed_ports):
    try:
        file_name = f"port_results_{ip.replace('.', '_')}.pdf"
        c = canvas.Canvas(file_name)
        c.setFont("Helvetica", 12)

        y = 800
        c.drawString(50, y, f"Port Scan Results - IP: {ip}")
        y -= 40

        # Open ports section
        c.drawString(50, y, "============= Open Ports =============")
        y -= 20

        if not open_ports:
            c.drawString(70, y, "No open ports found.")
            y -= 15
        else:
            for port in open_ports:
                c.drawString(70, y, f"Open {str(port)}")
                y -= 15

                if y < 50:
                    c.showPage()
                    c.setFont("Helvetica", 12)
                    y = 800

        y -= 20

        # Closed ports section
        c.drawString(50, y, "============= Closed Ports =============")
        y -= 15

        if not closed_ports:
            c.drawString(70, y, "No closed ports found.")
            y -= 15
        else:
            for port in closed_ports:
                c.drawString(70, y, f"Closed {str(port)}")
                y -= 15

                if y < 50:
                    c.showPage()
                    c.setFont("Helvetica", 12)
                    y = 800

        c.save()
        print(f"\nPDF saved: {file_name}\n")

    except Exception as e:
        print(f"PDF save error: {e}")


def port_scanner():
    while True:
        print("""
        ========== WELCOME TO PORT SCANNER ==========
        Options:
        1 - Show Open Ports
        2 - Show Closed Ports
        3 - Show Open + Closed Ports
        4 - Exit
        """)

        choice = input("Enter an option: ")

        if choice == "4":
            print("Exiting program...")
            break

        ip = input("\nEnter an IP address: ")

        open_ports = []
        closed_ports = []

        print("Scanning ports 1 - 1024...\n")

        for port in range(1, 1025):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.2)
                result = s.connect_ex((ip, port))
            except Exception:
                closed_ports.append(port)
                continue
            finally:
                s.close()

            if result == 0:
                open_ports.append(port)
            else:
                closed_ports.append(port)

        # Option 1 - Open ports
        if choice == "1":
            print("=========== Open Ports ===========")
            if not open_ports:
                print("No open ports found!")
            else:
                for p in open_ports:
                    print(f"Open {p}")

        # Option 2 - Closed ports
        elif choice == "2":
            print("=========== Closed Ports ===========")
            print(f"{len(closed_ports)} closed ports found.")

            show = input("Show all closed ports? (y/n): ")
            if show.lower() == "y":
                for p in closed_ports:
                    print(f"Closed {p}")

        # Option 3 - Open + Closed
        elif choice == "3":
            print("=========== Open Ports ===========")
            if not open_ports:
                print("No open ports found!")
            else:
                for p in open_ports:
                    print(f"Open {p}")

            print("=========== Closed Ports ===========")
            print(f"{len(closed_ports)} closed ports found.")

            show = input("Show all closed ports? (y/n): ")
            if show.lower() == "y":
                for p in closed_ports:
                    print(f"Closed {p}")

            save = input("\nSave results to PDF? (y/n): ")
            if save.lower() == "y":
                save_pdf(ip, open_ports, closed_ports)

        else:
            print("Invalid option!")


port_scanner()
