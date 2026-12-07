"""LPIC-1 test generator — prepares one test file per topic (101-110).

Questions are based on the LPIC-1 (exams 101-500 / 102-500) objectives and
the study materials in book/lpic/LPIC-1. Output goes to json/lpic/.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import A, Q, QN, dump_json

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "json", "lpic")


def write(name, title, desc, questions, time_limit=600):
    os.makedirs(OUT_DIR, exist_ok=True)
    dump_json(title, desc, questions, os.path.join(OUT_DIR, name), time_limit=time_limit)


# ===================== 101 System Architecture =====================
q = []
q.append(Q("Какая команда выводит подробную информацию о процессоре (модель, ядра, частоту)?",
    [A("lscpu", True), A("lspci", False), A("lsusb", False), A("lshw --cpu-only", False)]))
q.append(Q("Какие команды показывают устройства, подключённые к шинам PCI и USB соответственно?",
    [A("lspci", True), A("lsusb", True), A("lsblk", False), A("lscpu", False),
     A("lsmod", False)]))
q.append(Q("В каком файле содержится информация о прерываниях (IRQ), используемых устройствами?",
    [A("/proc/interrupts", True), A("/proc/cpuinfo", False), A("/etc/interrupts", False),
     A("/sys/irq", False)]))
q.append(Q("Какой параметр ядра добавляют в строку загрузчика GRUB для входа в режим восстановления (rescue)?",
    [A("systemd.unit=rescue.target", True), A("init=rescue", False),
     A("grub.rescue=1", False), A("boot.mode=rescue", False)]))
q.append(Q("Какая команда переключает текущую цель systemd на режим без графики?",
    [A("systemctl isolate multi-user.target", True),
     A("systemctl set-default graphical.target", False),
     A("runlevel 5", False),
     A("init 6", False)]))
q.append(Q("Сколько основных (primary) разделов допускает таблица разделов MBR?",
    [A("4", True), A("2", False), A("8", False), A("16", False)], qtype=3))
q.append(Q("Какие команды позволяют проанализировать время загрузки системы и критический путь юнитов?",
    [A("systemd-analyze blame", True), A("systemd-analyze critical-chain", True),
     A("systemd-analyze time", True), A("systemd-analyze repair", False),
     A("journalctl --boot", False)]))
q.append(Q("Какая команда устанавливает загрузчик GRUB в MBR диска /dev/sda?",
    [A("grub-install /dev/sda", True), A("update-grub /dev/sda", False),
     A("grub-mkconfig /dev/sda", False), A("install-grub /dev/sda", False)]))
write("LPIC1_101_System_Architecture.json",
      "LPIC-1 — Тема 101: System Architecture",
      "Подготовительный тест по теме 101 экзамена LPIC-1 101-500: оборудование, загрузка, runlevels/targets.",
      q)

# ===================== 102 Installation and Package Management =====================
q = []
q.append(Q("Какая команда генерирует итоговый конфигурационный файл GRUB (grub.cfg) на Debian/Ubuntu?",
    [A("update-grub", True), A("grub-install", False), A("grub2-mkconfig", False),
     A("grub-setup", False)]))
q.append(Q("Какая утилита показывает разделяемые библиотеки, от которых зависит исполняемый файл?",
    [A("ldd", True), A("ldconfig", False), A("nm", False), A("objdump", False)]))
q.append(Q("В каком файле перечислены каталоги для поиска разделяемых библиотек при загрузке?",
    [A("/etc/ld.so.conf", True), A("/etc/libraries.conf", False),
     A("/etc/libpath", False), A("/etc/ldconfig.conf", False)]))
q.append(Q("Какая команда Debian удаляет пакет вместе с его конфигурационными файлами?",
    [A("apt-get purge пакет", True), A("apt-get remove пакет", False),
     A("dpkg --remove пакет", False), A("apt-get clean пакет", False)]))
q.append(Q("Какая команда dpkg показывает список файлов, установленных пакетом?",
    [A("dpkg -L пакет", True), A("dpkg -S пакет", False), A("dpkg -l пакет", False),
     A("dpkg -i пакет", False)]))
q.append(Q("Какой командой RPM-системы установить пакет из файла, игнорируя зависимости?",
    [A("rpm -ivh --nodeps пакет.rpm", True), A("rpm -e --force пакет.rpm", False),
     A("yum --ignore пакет.rpm", False), A("rpm -Uvh --clean пакет.rpm", False)]))
q.append(Q("Какая утилита определяет, запущена ли система внутри виртуальной машины?",
    [A("systemd-detect-virt", True), A("virt-check", False), A("vmstat -v", False),
     A("detectvm", False)]))
write("LPIC1_102_Installation_and_Package_Management.json",
      "LPIC-1 — Тема 102: Installation and Package Management",
      "Подготовительный тест по теме 102 экзамена LPIC-1 101-500: разметка диска, GRUB, библиотеки, dpkg/apt, rpm/yum.",
      q)

# ===================== 103 GNU and Unix Commands =====================
q = []
q.append(Q("Что выполняет команда history в bash?",
    [A("Показывает список ранее выполненных команд", True),
     A("Очищает историю команд", False),
     A("Повторяет последнюю команду", False),
     A("Показывает запущенные процессы", False)]))
q.append(Q("Какая команда удаляет соседние повторяющиеся строки из отсортированного ввода?",
    [A("uniq", True), A("sort", False), A("tr", False), A("paste", False)]))
q.append(Q("Какая конструкция перенаправляет стандартный поток ошибок (stderr) в тот же файл, что и stdout?",
    [A("2>&1", True), A("1>&2", False), A(">2", False), A("&>2", False)]))
q.append(Q("Какой сигнал по умолчанию отправляет команда kill без указания номера сигнала?",
    [A("SIGTERM (15)", True), A("SIGKILL (9)", False), A("SIGHUP (1)", False),
     A("SIGSTOP (19)", False)]))
q.append(Q("В каком диапазоне значений задаётся приоритет планировщика nice?",
    [A("от -20 до 19", True), A("от 0 до 100", False), A("от -10 до 10", False),
     A("от 1 до 99", False)]))
q.append(Q("Какие команды используются для поиска файлов по имени в реальном времени и по базе данных?",
    [A("find", True), A("locate", True), A("which", False), A("grep", False),
     A("updatedb", False)]))
q.append(Q("Какая команда архивирует каталог dir в сжатый файл archive.tar.gz?",
    [A("tar -czvf archive.tar.gz dir", True), A("tar -xzvf archive.tar.gz dir", False),
     A("gzip -r archive.tar.gz dir", False), A("tar -cjvf archive.tar.gz dir", False)]))
q.append(Q("Какая команда меняет приоритет уже запущенного процесса с PID 1234 на значение 10?",
    [A("renice -n 10 -p 1234", True), A("nice -n 10 1234", False),
     A("kill -10 1234", False), A("chrt -p 10 1234", False)]))
write("LPIC1_103_GNU_and_Unix_Commands.json",
      "LPIC-1 — Тема 103: GNU and Unix Commands",
      "Подготовительный тест по теме 103 экзамена LPIC-1 101-500: командная строка, фильтры, потоки, процессы, регулярные выражения.",
      q)

# ===================== 104 Devices, Filesystems, FHS =====================
q = []
q.append(Q("Какая команда создаёт файловую систему ext4 на разделе /dev/sdb1?",
    [A("mkfs.ext4 /dev/sdb1", True), A("fdisk.ext4 /dev/sdb1", False),
     A("mkswap /dev/sdb1", False), A("format -t ext4 /dev/sdb1", False)]))
q.append(Q("Какие поля содержит строка файла /etc/fstab?",
    [A("устройство", True), A("точка монтирования", True), A("тип ФС", True),
     A("опции монтирования", True), A("dump", True), A("pass (порядок fsck)", True),
     A("UUID", False)]))
q.append(Q("Какой опцией /etc/fstab отключают автоматическое монтирование при загрузке?",
    [A("noauto", True), A("nodump", False), A("ro", False), A("defaults", False)]))
q.append(Q("Что означает установка бита Sticky (например, 1777 на /tmp)?",
    [A("Удалять файл может только владелец файла или владелец каталога", True),
     A("Файл выполняется с правами владельца", False),
     A("Группа наследуется всеми новыми файлами", False),
     A("Запрещено чтение каталога", False)]))
q.append(Q("Какая команда создаёт символическую (мягкую) ссылку link на файл target?",
    [A("ln -s target link", True), A("ln target link", False),
     A("ln -h target link", False), A("link -s target link", False)]))
q.append(Q("Какое значение umask даёт новые файлы с правами 644 и каталоги 755?",
    [A("022", True), A("002", False), A("077", False), A("027", False)]))
q.append(Q("Какая команда обновляет базу данных для утилиты locate?",
    [A("updatedb", True), A("locate -u", False), A("mlocate --rebuild", False),
     A("find --update", False)]))
q.append(Q("В каком каталоге по FHS хранятся переменные данные (логи, спулы, кэш)?",
    [A("/var", True), A("/usr", False), A("/etc", False), A("/opt", False)]))
write("LPIC1_104_Devices_Filesystems_FHS.json",
      "LPIC-1 — Тема 104: Devices, Filesystems, FHS",
      "Подготовительный тест по теме 104 экзамена LPIC-1 101-500: разделы, ФС, монтирование, права, ссылки, FHS.",
      q)

# ===================== 105 Shells and Shell Scripting =====================
q = []
q.append(Q("Какая команда делает переменную окружения доступной дочерним процессам в bash?",
    [A("export ИМЯ", True), A("set ИМЯ", False), A("env ИМЯ", False),
     A("local ИМЯ", False)]))
q.append(Q("Какие файлы bash читает при интерактивном входе (login shell)?",
    [A("/etc/profile", True), A("~/.bash_profile", True), A("~/.bashrc", True),
     A("/etc/bashrc.local", False), A("~/.profile.sh", False)]))
q.append(Q("Что хранит специальная переменная $? в bash?",
    [A("Код возврата последней выполненной команды", True),
     A("PID текущего процесса", False),
     A("Количество аргументов скрипта", False),
     A("Имя текущего пользователя", False)]))
q.append(Q("Какая переменная содержит количество позиционных параметров скрипта?",
    [A("$#", True), A("$0", False), A("$*", False), A("$?", False)]))
q.append(Q("Какая строка (shebang) в начале скрипта указывает на интерпретатор bash?",
    [A("#!/bin/bash", True), A("#/bin/bash", False), A("#!/bin/sh/bash", False),
     A("%!/bin/bash", False)]))
q.append(Q("Какая команда создаёт псевдоним ll для команды 'ls -l' в текущей сессии?",
    [A("alias ll='ls -l'", True), A("link ll='ls -l'", False),
     A("set ll='ls -l'", False), A("alias 'ls -l' ll", False)]))
q.append(Q("Что проверяет конструкция test -f файл (или [ -f файл ])?",
    [A("Существование файла и что это обычный файл", True),
     A("Что файл исполняемый", False),
     A("Что файл является каталогом", False),
     A("Что файл пустой", False)]))
write("LPIC1_105_Shells_and_Shell_Scripting.json",
      "LPIC-1 — Тема 105: Shells and Shell Scripting",
      "Подготовительный тест по теме 105 экзамена LPIC-1 102-500: окружение оболочки, переменные, простые скрипты.",
      q)

# ===================== 106 User Interfaces and Desktops =====================
q = []
q.append(Q("Какая команда запускает графическую сессию X11 из текстовой консоли?",
    [A("startx", True), A("xinit-gui", False), A("xserver start", False),
     A("display start", False)]))
q.append(Q("Какая переменная окружения указывает клиентам X11, к какому дисплею подключаться?",
    [A("DISPLAY", True), A("X11", False), A("SCREEN", False), A("XAUTHORITY", False)]))
q.append(Q("Какая утилита управляет разрешением и поворотом экрана в X11?",
    [A("xrandr", True), A("xhost", False), A("xauth", False), A("xset", False)]))
q.append(Q("Какие из перечисленных являются менеджерами дисплея (display manager)?",
    [A("GDM", True), A("LightDM", True), A("SDDM", True), A("XWayland", False),
     A("Wayland", False)]))
q.append(Q("Какая программа является экранным диктором (screen reader) для среды GNOME?",
    [A("Orca", True), A("Dasher", False), A("Emacspeak", False), A("Xkbset", False)]))
q.append(Q("Какая команда позволяет указать, каким клиентам разрешено подключаться к X-серверу (устаревший механизм)?",
    [A("xhost", True), A("xauth", False), A("xrandr", False), A("xmodmap", False)]))
write("LPIC1_106_User_Interfaces_and_Desktops.json",
      "LPIC-1 — Тема 106: User Interfaces and Desktops",
      "Подготовительный тест по теме 106 экзамена LPIC-1 102-500: X11, графические окружения, доступность.",
      q)

# ===================== 107 Administrative Tasks =====================
q = []
q.append(Q("Какая команда создаёт нового пользователя в Debian/Ubuntu с интерактивной настройкой?",
    [A("adduser имя", True), A("useradd имя", False), A("newuser имя", False),
     A("usermod имя", False)]))
q.append(Q("В каком файле хранятся хеши паролей пользователей?",
    [A("/etc/shadow", True), A("/etc/passwd", False), A("/etc/group", False),
     A("/etc/security/passwd", False)]))
q.append(Q("Какие поля есть в строке /etc/passwd?",
    [A("имя пользователя", True), A("UID", True), A("GID", True),
     A("домашний каталог", True), A("командная оболочка", True), A("хеш пароля", False)]))
q.append(Q("Какая команда управляет сроками действия пароля пользователя?",
    [A("chage", True), A("passwd -a", False), A("usermod --age", False),
     A("expiry", False)]))
q.append(Q("Какие каталоги используются системой cron для задач с расписанием?",
    [A("/etc/cron.d", True), A("/etc/crontab", True), A("/var/spool/cron", True),
     A("/etc/schedule", False), A("/var/cron.daily", False)]))
q.append(Q("Какая команда показывает доступные локали в системе?",
    [A("locale -a", True), A("locale --all-lists", False), A("localectl list-x11", False),
     A("locale -show", False)]))
write("LPIC1_107_Administrative_Tasks.json",
      "LPIC-1 — Тема 107: Administrative Tasks",
      "Подготовительный тест по теме 107 экзамена LPIC-1 102-500: пользователи и группы, планировщики задач, локализация.",
      q)

# ===================== 108 Essential System Services =====================
q = []
q.append(Q("Какая команда показывает и устанавливает системное время и часовой пояс в systemd?",
    [A("timedatectl", True), A("hwclock --set", False), A("date --timezone", False),
     A("clockconfig", False)]))
q.append(Q("Какая команда синхронизирует аппаратные часы с системными?",
    [A("hwclock --systohc", True), A("hwclock --hctosys", False),
     A("date --hwclock", False), A("timedatectl --sync-hw", False)]))
q.append(Q("Какой демон отвечает за сбор и запись системных журналов в классических системах?",
    [A("rsyslogd", True), A("journald", False), A("syslog-ng", False), A("logrotate", False)]))
q.append(Q("Какая утилита просматривает журнал systemd (journal)?",
    [A("journalctl", True), A("rsyslog", False), A("dmesg -j", False), A("logread", False)]))
q.append(Q("Какая команда пересобирает базу псевдонимов почты из /etc/aliases?",
    [A("newaliases", True), A("postmap /etc/aliases", False), A("aliasdb", False),
     A("mailq --rebuild", False)]))
q.append(Q("Какие команды используются для работы с заданиями печати в CUPS?",
    [A("lp", True), A("lpr", True), A("lpq", True), A("lprm", True),
     A("printctl", False), A("cupsadd", False)]))
write("LPIC1_108_Essential_System_Services.json",
      "LPIC-1 — Тема 108: Essential System Services",
      "Подготовительный тест по теме 108 экзамена LPIC-1 102-500: время, журналирование, MTA, печать.",
      q)

# ===================== 109 Networking Fundamentals =====================
q = []
q.append(Q("Какая команда современного набора iproute2 показывает IP-адреса интерфейсов?",
    [A("ip addr", True), A("ipconfig", False), A("ifconfig -ip", False),
     A("netstat -i", False)]))
q.append(Q("Какая команда показывает таблицу маршрутизации в iproute2?",
    [A("ip route", True), A("route -show", False), A("ip gateway", False),
     A("netstat -r -ip", False)]))
q.append(Q("В каком файле настраивается сопоставление имён хостов и IP-адресов локально?",
    [A("/etc/hosts", True), A("/etc/resolv.conf", False), A("/etc/nsswitch.conf", False),
     A("/etc/hostname", False)]))
q.append(Q("Какой файл указывает DNS-серверы для разрешения имён?",
    [A("/etc/resolv.conf", True), A("/etc/hosts", False), A("/etc/dns.conf", False),
     A("/etc/named.conf", False)]))
q.append(Q("Какая утилита выполняет DNS-запросы и показывает записи домена (аналог dig)?",
    [A("nslookup", True), A("host", True), A("dig", True), A("ping -dns", False),
     A("traceroute -n", False)]))
q.append(Q("Какая команда проверяет доступность узла с помощью ICMP-эхо-запросов?",
    [A("ping", True), A("traceroute", False), A("ss", False), A("arp", False)]))
q.append(Q("Какой порт по умолчанию использует протокол SSH?",
    [A("22", True), A("23", False), A("80", False), A("443", False)], qtype=3))
q.append(Q("Какая утилита NetworkManager управляет подключениями из командной строки?",
    [A("nmcli", True), A("ifup", False), A("netctl", False), A("ipmgr", False)]))
write("LPIC1_109_Networking_Fundamentals.json",
      "LPIC-1 — Тема 109: Networking Fundamentals",
      "Подготовительный тест по теме 109 экзамена LPIC-1 102-500: IP-протоколы, настройка сети, диагностика, DNS-клиент.",
      q)

# ===================== 110 Security =====================
q = []
q.append(Q("Какая команда показывает прослушиваемые TCP/UDP-порты вместе с процессами (iproute2)?",
    [A("ss -tulpn", True), A("netstat -an", False), A("ifconfig -ports", False),
     A("ip ports", False)]))
q.append(Q("Какая утилита перечисляет открытые файлы и сетевые соединения процессов?",
    [A("lsof", True), A("fuser", False), A("ss -files", False), A("openfiles", False)]))
q.append(Q("Какие права доступа рекомендуется устанавливать на файл /etc/shadow?",
    [A("640 (root:shadow)", True), A("777", False), A("644", False), A("600 (для всех)", False)]))
q.append(Q("Какая команда генерирует пару ключей SSH (открытый и закрытый)?",
    [A("ssh-keygen", True), A("ssh-copy-id", False), A("openssl ssh", False),
     A("gpg --gen-ssh", False)]))
q.append(Q("Какая утилита шифрует и расшифровывает данные с помощью симметричного и асимметричного шифрования в OpenPGP?",
    [A("gpg", True), A("openssl enc-ssh", False), A("ssh-crypt", False), A("aespipe", False)]))
q.append(Q("Какая команда копирует файл на удалённый хост по протоколу SSH?",
    [A("scp файл user@host:/путь", True), A("cp файл ssh://host/путь", False),
     A("rsync --http файл host:/путь", False), A("ftp put файл host", False)]))
q.append(Q("Какая команда показывает открытые порты узла с помощью сканера nmap?",
    [A("nmap host", True), A("nmap -scan host", False), A("portmap host", False),
     A("nmap --list host", False)]))
write("LPIC1_110_Security.json",
      "LPIC-1 — Тема 110: Security",
      "Подготовительный тест по теме 110 экзамена LPIC-1 102-500: администрирование безопасности, защита хоста, шифрование данных.",
      q)

print("LPIC-1 tests written to:", OUT_DIR)
