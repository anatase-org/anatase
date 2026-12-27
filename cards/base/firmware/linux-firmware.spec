%global debug_package %{nil}

%global _firmwarepath	/usr/lib/firmware
%define _binaries_in_noarch_packages_terminate_build 0

Name:		linux-firmware
Version:	20261224.an01
Release:	1%{?dist}
Summary:	Firmware files used by the Linux kernel
License:	GPL-1.0-or-later AND GPL-2.0-or-later AND MIT AND LicenseRef-Fedora-Firmware
URL:		http://www.kernel.org/
BuildArch:	noarch

Source0:	https://github.com/anatase-org/linux-firmware/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
Patch0: 0001-amd-fix-linking-of-AMD-SEV-firmware.patch

BuildRequires:	make
BuildRequires:	git-core
BuildRequires:	python3
%if %{undefined rhel}
BuildRequires:	parallel
# Not required but de-dupes FW so reduces size
BuildRequires:	rdfind
%endif

Requires:	linux-firmware-whence = %{version}-%{release}
Requires:	((linux-firmware = %{version}-%{release}) if linux-firmware)
Recommends:	qcom-wwan-firmware
Recommends:	amd-gpu-firmware
Recommends:	amd-ucode-firmware
Recommends:	atheros-firmware
Recommends:	brcmfmac-firmware
Recommends:	cirrus-audio-firmware
Recommends:	intel-audio-firmware
Recommends:	intel-gpu-firmware
Recommends:	mt7xxx-firmware
Recommends:	nvidia-gpu-firmware
Recommends:	nxpwireless-firmware
Recommends:	realtek-firmware
Recommends:	tiwilink-firmware

%description
This package includes firmware files required for some devices to
operate.

%package whence
Summary:	WHENCE License file
License:	GPL-1.0-or-later AND GPL-2.0-or-later AND MIT AND LicenseRef-Fedora-Firmware
%description whence
This package contains the WHENCE license file which documents the vendor license details.

# GPU firmwares
%package -n amd-gpu-firmware
Summary:	Firmware for AMD GPUs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n amd-gpu-firmware
Firmware for AMD amdgpu and radeon GPUs.

%package -n intel-gpu-firmware
Summary:	Firmware for Intel GPUs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
Recommends:	intel-npu-firmware
%description -n intel-gpu-firmware
Firmware for Intel GPUs including GuC (Graphics Microcontroller), HuC (HEVC/H.265
Microcontroller) and DMC (Display Microcontroller) firmware for Skylake and later
platforms.

%package -n intel-npu-firmware
Summary:	Firmware for Intel VPU/NPU accelerators
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n intel-npu-firmware
Firmware for Intel NPU and VPU accelerators for Intel Core Ultra Series 1-3.

%package -n nvidia-gpu-firmware
Summary:	Firmware for NVIDIA GPUs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n nvidia-gpu-firmware
Firmware for NVIDIA GPUs.

# Microcode updates
%package -n amd-ucode-firmware
Summary:	Microcode updates for AMD CPUs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n amd-ucode-firmware
Microcode updates for AMD CPUs, AMD SEV and AMD TEE.

# WiFi/Bluetooth/WWAN firmwares
%package -n atheros-firmware
Summary:	Firmware for Qualcomm Atheros WiFi/Bluetooth adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n atheros-firmware
Firmware for Qualcomm Atheros ath6k/ath9k/ath10k/ath11k WiFi adapters.

%package -n brcmfmac-firmware
Summary:	Firmware for Broadcom/Cypress brcmfmac WiFi/Bluetooth adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n brcmfmac-firmware
Firmware for Broadcom/Cypress brcmfmac WiFi/Bluetooth adapters.

%package -n iwlegacy-firmware
Summary:	Firmware for Intel(R) Wireless WiFi Link 3945(A)BG and 4965AGN adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n iwlegacy-firmware
This package contains the firmware required by the iwlegacy driver
for Linux. This includes the 3945(A)BG and 4965AGN WiFi NICs. Usage
of the firmware is subject to the terms and conditions contained
inside the provided LICENSE file. Please read it carefully.

%package -n iwlwifi-dvm-firmware
Summary:	DVM Firmware for Intel(R) Wireless WiFi adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
Requires:	iwlbluetooth-firmware = %{version}-%{release}
%description -n iwlwifi-dvm-firmware
This package contains the firmware required by the iwlwifi driver
for Linux built with DVM firmware support (CONFIG_IWLDVM=y/m). Usage of
the firmware is subject to the terms and conditions contained inside the
provided LICENSE file. Please read it carefully.

%package -n iwlwifi-mvm-firmware
Summary:	MVM Firmware for Intel(R) Wireless WiFi adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
Requires:	iwlbluetooth-firmware = %{version}-%{release}
# Same hardware, newer firmware with a different driver, enables smooth migration
Requires:	iwlwifi-mld-firmware = %{version}-%{release}
%description -n iwlwifi-mvm-firmware
This package contains the firmware required by the iwlwifi driver
for Linux built with MVM firmware support (CONFIG_IWLMVM=y/m).  Usage of
the firmware is subject to the terms and conditions contained inside the
provided LICENSE file. Please read it carefully.

%package -n iwlwifi-mld-firmware
Summary:	MLD Firmware for Intel(R) Wireless WiFi adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
Requires:	iwlbluetooth-firmware = %{version}-%{release}
%description -n iwlwifi-mld-firmware
This package contains the firmware required by the iwlwifi driver
for Linux built with MLD firmware support (CONFIG_IWLMLD=y/m).  Usage of
the firmware is subject to the terms and conditions contained inside the
provided LICENSE file. Please read it carefully.

%package -n iwlbluetooth-firmware
Summary:	Bluetooth Firmware for Intel(R) Wireless WiFi adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n iwlbluetooth-firmware
This package contains the firmware required by the iwlwifi devices that
support bluetooth.

%package -n libertas-firmware
Summary:	Firmware for Marvell Libertas SD/USB WiFi Network Adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n libertas-firmware
Firmware for the Marvell Libertas series of WiFi Network Adapters
Including the SD 8686/8787 and USB 8388/8388.

%package -n mt7xxx-firmware
Summary:	Firmware for Mediatek 7600/7900 series WiFi/Bluetooth adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n mt7xxx-firmware
Firmware for Mediatek 7600/7900 series WiFi/Bluetooth adapters

%package -n nxpwireless-firmware
Summary:	Firmware for NXP WiFi/Bluetooth/UWB adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n nxpwireless-firmware
Firmware for NXP WiFi/Bluetooth/UWB adapters.

%package -n realtek-firmware
Summary:	Firmware for Realtek WiFi/Bluetooth adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n realtek-firmware
Firmware for Realtek WiFi/Bluetooth adapters

%package -n qcom-wwan-firmware
Summary:	Firmware for Qualcomm Wireless WAN modems
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n qcom-wwan-firmware
Firmware for Qualcomm Snapdragon X-series (SDX) wireless WAN modems used
across numerous WWAN cards from numerous vendors.

%package -n tiwilink-firmware
Summary:	Firmware for Texas Instruments WiFi/Bluetooth adapters
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n tiwilink-firmware
Firmware for Texas Instruments WiFi/Bluetooth adapters

# SMART NIC and network switch firmwares
%package -n liquidio-firmware
Summary:	Firmware for Cavium LiquidIO Intelligent Server Adapter
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n liquidio-firmware
Firmware for Cavium LiquidIO Intelligent Server Adapter

%package -n mlxsw_spectrum-firmware
Summary:	Firmware for Mellanox Spectrum 1/2/3 Switches
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n mlxsw_spectrum-firmware
Firmware for Mellanox Spectrumi series 1/2/3 ethernet switches.

%package -n mrvlprestera-firmware
Summary:	Firmware for Marvell Prestera Switchdev/ASIC devices
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n mrvlprestera-firmware
Firmware for Marvell Prestera Switchdev/ASIC devices

%package -n netronome-firmware
Summary:	Firmware for Netronome Smart NICs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n netronome-firmware
Firmware for Netronome Smart NICs

%package -n qcom-accel-firmware
Summary:	Firmware for Qualcomm Technologies data center / Open-vRAN Accelerators
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n qcom-accel-firmware
Firmware for Qualcomm Technologies data center and Open-vRAN accelerators
including the X100 5G RAN Accelerator Card, the QRU100 5G RAN Platform
and the Cloud AI 100.

%package -n qed-firmware
Summary:	Firmware for Marvell FastLinQ adapters family
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n qed-firmware
Firmware for Marvell FastLinQ adapters family (QDE), this device
supports RoCE (RDMA over Converged Ethernet), iSCSI, iWARP, FCoE
and ethernet including SRIOV, DCB etc.

# Silicon Vendor specific
%package -n mediatek-firmware
Summary:	Firmware for Mediatek SoCs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n mediatek-firmware
Firmware for various compoents in Mediatek SoCs, in particular SCP.

%package -n qcom-firmware
Summary:	Firmware for Qualcomm SoCs
License:	BSD-3-Clause AND LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
Requires:	atheros-firmware = %{version}-%{release}
%description -n qcom-firmware
Firmware for various compoents in Qualcomm SoCs including Adreno GPUs,
Venus video encode/decode, Audio DSP, Compute DSP, modem, Sensor DSPs.

# Vision and ISP hardware
%package -n intel-vsc-firmware
Summary:	Firmware files for Intel Visual Sensing Controller (IVSC)
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n intel-vsc-firmware
Firmware files for Intel Visual Sensing Controller (IVSC) for
Tiger Lake, Alder Lake and Raptor Lake SoCs and the IPU3/6 firmware.

# Sound codec hardware
%package -n cirrus-audio-firmware
Summary:	Firmware for Cirrus audio amplifiers and codecs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n cirrus-audio-firmware
Firmware for Cirrus audio amplifiers and codecs

%package -n intel-audio-firmware
Summary:	Firmware for Intel audio DSP amplifiers and codecs
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n intel-audio-firmware
Firmware for Intel audio DSP amplifiers and codecs

# Random other hardware
%package -n dvb-firmware
Summary:	Firmware for various DVB broadcast receivers
License:	LicenseRef-Fedora-Firmware
Requires:	linux-firmware-whence = %{version}-%{release}
%description -n dvb-firmware
Firmware for various DVB broadcast receivers. These include the
Siano DTV devices, devices based on Conexant chipsets (cx18,
cx23885, cx23840, cx231xx), Xceive xc4000/xc5000, DiBcom dib0700,
Terratec H5 DRX-K, ITEtech IT9135 Ax and Bx, and av7110.

%prep
%autosetup -S git -p1 -n %{name}-%{version}

%build

%install
install -dm 0755 %{buildroot}/%{_firmwarepath}/updates

%make_build DESTDIR=%{buildroot}/ FIRMWAREDIR=%{_firmwarepath} install-xz
%if %{undefined rhel}
%make_build DESTDIR=%{buildroot}/ FIRMWAREDIR=%{_firmwarepath} dedup
%endif

#Cleanup files we don't want to ship
pushd %{buildroot}/%{_firmwarepath}
# Remove firmware shipped in separate packages already
# Perhaps these should be built as subpackages of linux-firmware?
rm -rf ess korg sb16 yamaha

# Remove firmware for Creative CA0132 HD as it's in alsa-firmware
rm -f ctefx.bin* ctspeq.bin*

# Remove source files we don't need to install
rm -rf carl9170fw
rm -rf cis/{src,Makefile}
rm -f atusb/ChangeLog
rm -f av7110/{Boot.S,Makefile}
rm -f dsp56k/{bootstrap.asm,concat-bootstrap.pl,Makefile}
rm -f iscis/{*.c,*.h,README,Makefile}
rm -f keyspan_pda/{keyspan_pda.S,xircom_pgs.S,Makefile}
rm -f usbdux/*dux */*.asm

# No need to install old firmware versions where we also provide newer versions
# which are preferred and support the same (or more) hardware
rm -f libertas/sd8686_v8*
rm -f libertas/usb8388_v5.bin*

# Remove superfluous infra files
rm -f check_whence.py Makefile README
popd

# Create file list but exclude firmwares that we place in subpackages
FILEDIR=`pwd`
pushd %{buildroot}/%{_firmwarepath}
find . \! -type d > $FILEDIR/linux-firmware.files
find . -type d | sed -e '/^.$/d' > $FILEDIR/linux-firmware.dirs
popd
sed -i -e 's:^./::' linux-firmware.{files,dirs}
sed \
	-i -e '/^a300_p/d' \
	-i -e '/^amdgpu/d' \
	-i -e '/^amdnpu/d' \
	-i -e '/^amd/d' \
	-i -e '/^amdtee/d' \
	-i -e '/^amd-ucode/d' \
	-i -e '/^ar3k/d' \
	-i -e '/^ath6k/d' \
	-i -e '/^ath9k_htc/d' \
	-i -e '/^ath10k/d' \
	-i -e '/^ath11k/d' \
	-i -e '/^ath12k/d' \
	-i -e '/^as102_data/d' \
	-i -e '/^av7110/d' \
	-i -e '/^brcm/d' \
	-i -e '/^cirrus/d' \
	-i -e '/^cmmb/d' \
	-i -e '/^cypress/d' \
	-i -e '/^dvb/d' \
	-i -e '/^i915/d' \
	-i -e '/^intel\/avs/d' \
	-i -e '/^intel\/catpt/d' \
	-i -e '/^intel\/IntcSST2.bin/d' \
	-i -e '/^intel\/dsp_fw/d' \
	-i -e '/^intel\/fw_sst/d' \
	-i -e '/^intel\/ibt/d' \
	-i -e '/^intel\/ipu/d' \
	-i -e '/^intel\/ipu3/d' \
	-i -e '/^intel\/irci_irci/d' \
	-i -e '/^intel\/vpu/d' \
	-i -e '/^intel\/vsc/d' \
	-i -e '/^isdbt/d' \
	-i -e '/^iwlwifi/d' \
	-i -e '/^intel\/iwlwifi/d' \
	-i -e '/^nvidia\/a/d' \
	-i -e '/^nvidia\/g/d' \
	-i -e '/^nvidia\/tu/d' \
	-i -e '/^libertas/d' \
	-i -e '/^liquidio/d' \
	-i -e '/^mellanox/d' \
	-i -e '/^mediatek/d' \
	-i -e '/^mrvl\/prestera/d' \
	-i -e '/^mrvl\/sd8787/d' \
	-i -e '/^mt76/d' \
	-i -e '/^netronome/d' \
	-i -e '/^nxp/d' \
	-i -e '/^qca/d' \
	-i -e '/^qcom/d' \
	-i -e '/^qed/d' \
	-i -e '/^radeon/d' \
	-i -e '/^rtl_bt/d' \
	-i -e '/^rtlwifi/d' \
	-i -e '/^rtw88/d' \
	-i -e '/^rtw89/d' \
	-i -e '/^sms1xxx/d' \
	-i -e '/^tdmb/d' \
	-i -e '/^ti-connectivity/d' \
	-i -e '/^v4l-cx2/d' \
	-i -e '/^xe/d' \
	linux-firmware.{files,dirs}
sed -i -e 's!^!/usr/lib/firmware/!' linux-firmware.{files,dirs}
sed -i -e 's/^/"/;s/$/"/' linux-firmware.files
sed -e 's/^/%%dir /' linux-firmware.dirs >> linux-firmware.files

# temporary workaround for directory->symlink changes/migration
%pretrans -n nvidia-gpu-firmware -p <lua>
path = "/usr/lib/firmware/nvidia/ad103"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end
path = "/usr/lib/firmware/nvidia/ad104"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end
path = "/usr/lib/firmware/nvidia/ad106"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end
path = "/usr/lib/firmware/nvidia/ad107"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end


%files -f linux-firmware.files
%license LICENSES/*
%dir %{_firmwarepath}

%files whence
%license LICENSE WHENCE

# GPU firmwares
%files -n amd-gpu-firmware
%license LICENSES/LICENSE.radeon LICENSES/LICENSE.amdgpu LICENSES/LICENSE.amdnpu
%{_firmwarepath}/amdgpu/
%{_firmwarepath}/amdnpu/
%{_firmwarepath}/radeon/

%files -n intel-gpu-firmware
%license LICENSES/LICENSE.i915
%license LICENSES/LICENSE.xe
%{_firmwarepath}/i915/
%{_firmwarepath}/xe/

%files -n intel-npu-firmware
%license LICENSES/LICENSE.intel-vpu
%dir %{_firmwarepath}/intel/vpu/
%{_firmwarepath}/intel/vpu/*

%files -n nvidia-gpu-firmware
%license LICENSES/LICENCE.nvidia
%dir %{_firmwarepath}/nvidia/
%{_firmwarepath}/nvidia/a*
%{_firmwarepath}/nvidia/g*
%{_firmwarepath}/nvidia/tu*

# Microcode updates
%files -n amd-ucode-firmware
%license LICENSES/LICENSE.amd-ucode
%{_firmwarepath}/amd/
%{_firmwarepath}/amdtee/
%{_firmwarepath}/amd-ucode/

# WiFi/Bluetooth firmwares
%files -n atheros-firmware
%license LICENSES/LICENCE.atheros-firmware
%license LICENSES/LICENSE.QualcommAtheros-ar3k
%license LICENSES/LICENSE.QualcommAtheros-ath10k
%license LICENSES/LICENCE.open-ath9k-htc-firmware
%license LICENSES/NOTICE.qca
%license LICENSES/LICENSE.qcom-3
%{_firmwarepath}/ar3k/
%{_firmwarepath}/ath6k/
%{_firmwarepath}/ath9k_htc/
%{_firmwarepath}/ath10k/
%{_firmwarepath}/ath11k/
%{_firmwarepath}/ath12k/
%{_firmwarepath}/qca/

%files -n brcmfmac-firmware
%license LICENSES/LICENCE.broadcom-bcm43xx
%license LICENSES/LICENCE.cypress
%{_firmwarepath}/brcm/
%{_firmwarepath}/cypress/

%files -n iwlegacy-firmware
%license LICENSES/LICENCE.iwlwifi-firmware
%{_firmwarepath}/iwlwifi-3945-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-3945-*.ucode*
%{_firmwarepath}/iwlwifi-4965-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-4965-*.ucode*

%files -n iwlwifi-dvm-firmware
%license LICENSES/LICENCE.iwlwifi-firmware
%{_firmwarepath}/iwlwifi-1??-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-1??-*.ucode*
%{_firmwarepath}/iwlwifi-1000-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-1000-*.ucode*
%{_firmwarepath}/iwlwifi-20?0-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-20?0-*.ucode*
%{_firmwarepath}/iwlwifi-5??0-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-5??0-*.ucode*
%{_firmwarepath}/iwlwifi-60?0-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-60?0-*.ucode*
%{_firmwarepath}/iwlwifi-6000g2?-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-6000g2?-*.ucode*

%files -n iwlwifi-mvm-firmware
%license LICENSES/LICENCE.iwlwifi-firmware
%{_firmwarepath}/iwlwifi-316?-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-316?-*.ucode*
%{_firmwarepath}/iwlwifi-726?-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-726?-*.ucode*
%{_firmwarepath}/iwlwifi-7265D-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-7265D-*.ucode*
%{_firmwarepath}/iwlwifi-8000C-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-8000C-*.ucode*
%{_firmwarepath}/iwlwifi-8265-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-8265-*.ucode*
%{_firmwarepath}/iwlwifi-9??0-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-9??0-*.ucode*
%{_firmwarepath}/iwlwifi-cc-a0-*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-cc-a0-*.ucode*
%{_firmwarepath}/iwlwifi-gl-c0*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-gl-c0*
%{_firmwarepath}/iwlwifi-ma-b0*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-ma-b0*
%{_firmwarepath}/iwlwifi-Qu*.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-Qu*.ucode*
%{_firmwarepath}/iwlwifi-ty-a0*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-ty-a0*
%{_firmwarepath}/iwlwifi-so-a0*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-so-a0*
%{_firmwarepath}/iwlwifi-bz-b0*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-bz-b0*
%exclude %{_firmwarepath}/iwlwifi-bz-b0*1??.ucode*
%exclude %{_firmwarepath}/intel/iwlwifi/iwlwifi-bz-b0*1??.ucode*
%exclude %{_firmwarepath}/iwlwifi-gl-c0*1??.ucode*
%exclude %{_firmwarepath}/intel/iwlwifi/iwlwifi-gl-c0*1??.ucode*

%files -n iwlwifi-mld-firmware
%license LICENSES/LICENCE.iwlwifi-firmware
%{_firmwarepath}/iwlwifi-bz-b0*1??.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-bz-b0*1??.ucode*
%{_firmwarepath}/iwlwifi-gl-c0*1??.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-gl-c0*1??.ucode*
%{_firmwarepath}/iwlwifi-sc-a0-*1??.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-sc-a0-*1??.ucode*
%{_firmwarepath}/iwlwifi-sc2-a0-wh-b0-c1??.ucode*
%{_firmwarepath}/intel/iwlwifi/iwlwifi-sc2-a0-wh-b0-c1??.ucode*

%files -n iwlbluetooth-firmware
%license LICENSES/LICENCE.ibt-firmware
%{_firmwarepath}/intel/ibt*

%files -n libertas-firmware
%license LICENSES/LICENCE.Marvell LICENSES/LICENCE.OLPC
%dir %{_firmwarepath}/libertas
%dir %{_firmwarepath}/mrvl
%{_firmwarepath}/libertas/*
%{_firmwarepath}/mrvl/sd8787*

%files -n mt7xxx-firmware
%license LICENSES/LICENCE.mediatek
%license LICENSES/LICENCE.ralink-a-mediatek-company-firmware
%dir %{_firmwarepath}/mediatek
%{_firmwarepath}/mediatek/mt76*
%{_firmwarepath}/mediatek/mt791*
%{_firmwarepath}/mediatek/mt7925/
%{_firmwarepath}/mediatek/mt7927/
%{_firmwarepath}/mediatek/mt7928/
%{_firmwarepath}/mediatek/mt7996/
%{_firmwarepath}/mediatek/BT*
%{_firmwarepath}/mediatek/WIFI*
%{_firmwarepath}/mt76*

%files -n nxpwireless-firmware
%license LICENSES/LICENSE.nxp
%dir %{_firmwarepath}/nxp
%{_firmwarepath}/nxp/*

%files -n qcom-wwan-firmware
%license LICENSES/LICENSE.qcom LICENSES/NOTICE.qcom
%dir %{_firmwarepath}/qcom
%{_firmwarepath}/qcom/sdx*/

%files -n realtek-firmware
%license LICENSES/LICENCE.rtlwifi-firmware.txt
%{_firmwarepath}/rtl_bt/
%{_firmwarepath}/rtlwifi/
%{_firmwarepath}/rtw88/
%{_firmwarepath}/rtw89/

%files -n tiwilink-firmware
%license LICENSES/LICENCE.ti-connectivity
%dir %{_firmwarepath}/ti-connectivity/
%{_firmwarepath}/ti-connectivity/*

# SMART NIC and network switch firmwares
%files -n liquidio-firmware
%license LICENSES/LICENCE.cavium-liquidio
%dir %{_firmwarepath}/liquidio
%{_firmwarepath}/liquidio/*

%files -n mrvlprestera-firmware
%license LICENSES/LICENCE.Marvell
%dir %{_firmwarepath}/mrvl/prestera
%{_firmwarepath}/mrvl/prestera/*

%files -n mlxsw_spectrum-firmware
%dir %{_firmwarepath}/mellanox/
%{_firmwarepath}/mellanox/*

%files -n netronome-firmware
%license LICENSES/LICENCE.Netronome
%dir %{_firmwarepath}/netronome
%{_firmwarepath}/netronome/*

%files -n qcom-accel-firmware
%license LICENSES/LICENSE.qcom LICENSES/NOTICE.qcom
%license LICENSES/LICENSE.qcom-3
%dir %{_firmwarepath}/qcom
%dir %{_firmwarepath}/qcom/aic100
%dir %{_firmwarepath}/qcom/qdu100
%{_firmwarepath}/qcom/aic100/*
%{_firmwarepath}/qcom/qdu100/*

%files -n qed-firmware
%dir %{_firmwarepath}/qed
%{_firmwarepath}/qed/*

# Silicon Vendor specific
%files -n mediatek-firmware
%license LICENSES/LICENCE.mediatek
%dir %{_firmwarepath}/mediatek
%{_firmwarepath}/mediatek/mt798?*
%{_firmwarepath}/mediatek/mt8173/
%{_firmwarepath}/mediatek/mt8183/
%{_firmwarepath}/mediatek/mt8186/
%{_firmwarepath}/mediatek/mt8188/
%{_firmwarepath}/mediatek/mt8189/
%{_firmwarepath}/mediatek/mt8192/
%{_firmwarepath}/mediatek/mt8195/
%{_firmwarepath}/mediatek/mt8196/
%{_firmwarepath}/mediatek/sof/
%{_firmwarepath}/mediatek/sof-tplg/

%files -n qcom-firmware
%license LICENSES/LICENSE.qcom LICENSES/LICENSE.qcom_yamato LICENSES/NOTICE.qcom
%license LICENSES/LICENSE.qcom-2
%license LICENSES/LICENSE.qcom-3
%license LICENSES/LICENCE.linaro
%dir %{_firmwarepath}/qcom
%{_firmwarepath}/a300_p*
%{_firmwarepath}/qcom/eliza/
%{_firmwarepath}/qcom/glymur/
%{_firmwarepath}/qcom/hawi/
%{_firmwarepath}/qcom/kaanapali/
%{_firmwarepath}/qcom/maili/
%{_firmwarepath}/qcom/molokai/
%{_firmwarepath}/qcom/nord/
%{_firmwarepath}/qcom/*.fw*
%{_firmwarepath}/qcom/*.bin*
%{_firmwarepath}/qcom/*.m*
%{_firmwarepath}/qcom/apq*/
%{_firmwarepath}/qcom/qcm*/
%{_firmwarepath}/qcom/qcs*/
%{_firmwarepath}/qcom/qrb*/
%{_firmwarepath}/qcom/sa*/
%{_firmwarepath}/qcom/shikra/
%{_firmwarepath}/qcom/sc*/
%{_firmwarepath}/qcom/sdm*/
%{_firmwarepath}/qcom/sm*/
%{_firmwarepath}/qcom/venus-*/
%{_firmwarepath}/qcom/vpu*/
%{_firmwarepath}/qcom/x1*/

# Vision and ISP hardware
%files -n intel-vsc-firmware
%license LICENSES/LICENSE.ivsc
%dir %{_firmwarepath}/intel/ipu/
%dir %{_firmwarepath}/intel/vsc/
%{_firmwarepath}/intel/ipu3-fw.bin*
%{_firmwarepath}/intel/irci_irci_ecr-master_20161208_0213_20170112_1500.bin*
%{_firmwarepath}/intel/ipu/*
%{_firmwarepath}/intel/vsc/*

# Sound codec hardware
%files -n cirrus-audio-firmware
%license LICENSES/LICENSE.cirrus
%dir %{_firmwarepath}/cirrus
%{_firmwarepath}/cirrus/*

%files -n intel-audio-firmware
%license LICENSES/LICENCE.adsp-sst LICENSES/LICENCE.IntcSST2
%dir %{_firmwarepath}/intel/
%dir %{_firmwarepath}/intel/avs/
%dir %{_firmwarepath}/intel/catpt/
%{_firmwarepath}/intel/avs/*
%{_firmwarepath}/intel/catpt/*
%{_firmwarepath}/intel/dsp_fw*
%{_firmwarepath}/intel/fw_sst*
%{_firmwarepath}/intel/IntcSST2.bin*

# Random other hardware
%files -n dvb-firmware
%license LICENSES/LICENSE.dib0700 LICENSES/LICENCE.it913x LICENSES/LICENCE.siano
%license LICENSES/LICENCE.xc4000 LICENSES/LICENCE.xc5000 LICENSES/LICENCE.xc5000c
%dir %{_firmwarepath}/av7110/
%{_firmwarepath}/av7110/*
%{_firmwarepath}/as102_data*
%{_firmwarepath}/cmmb*
%{_firmwarepath}/dvb*
%{_firmwarepath}/isdbt*
%{_firmwarepath}/sms1xxx*
%{_firmwarepath}/tdmb*
%{_firmwarepath}/v4l-cx2*

%changelog
* Fri Dec 25 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20261224-1
- Update to 20261224
- rtw89: 8852b: rollback parameters from fw v0.29.29.19
- qed: drop unsupported versions of QED firmware
- mellanox: De-dupe the line card firmwares
- mellanox: Remove unsupported versions of mlxsw spectrum
- mediatek MT7920: update bluetooth firmware to 20261207091145
- update firmware for MT7920 WiFi device
- intel: avs: Add AudioDSP base firmware for MBL/RPL platforms
- awinic: Add AW88399 firmware for Lenovo Hudson (17aa380a)
- intel: vsc: De-dupe some of the VSC firmware
- qcom: add ADSP2 firmware for Nord platform
- amlogic: Update w155s2 firmware to version 6b.10
- iwlwifi: Cleanup unused WiFi-7/WiFi-6E FW
- iwlwifi: Remove unused FW for WiFi 6/6E AX211/AX101/AX201/AX203
- iwlwifi: Removed unused FW for Wi-Fi 7 BExxx series
- iwlwifi: Remove old Wi-Fi 6E/6 AX211/AX411 and AX101/AX201/AX203
- iwlwifi: Remove old Wi-Fi 6E AX210 FW
- iwlwifi: Remove old Wi-Fi 6 AX101, AX201, AX203 FW revs
- iwlwifi: Remove old Wi-Fi 6E AX211, Wi-Fi 6E AX411
- iwlwifi: Remove unused Wireless-AC 9260, 9461, 9462, 9560 FW
- iwlwifi: Remove old 9xxx/AXx0x series firmware revs
- iwlwifi: Remove unused versions of the iwlwifi 8000/9000
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for a Dell product
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- cirrus: cs35l63: Add firmware for Cirrus Amps for some Dell products
- qcom: Relicense Maili firmware under LICENSE.qcom-3
- qcom: drop protection domain JSON files
- qcom: update ADSP firmware for qcs615 platform
- iwlwifi: add Bz/Sc FW for core24.100-32 release
- iwlwifi: Add Hr/Gf firmware for core24.100-32 release
- iwlwifi: update ty/So/Ma firmwares for core24.100-32 release
- iwlwifi: add Bz/Sc FW for core24.90-45713 release
- panthor: Add initial firmware for Architecture 15.x Arm Mali GPU
- nvidia: Add GV11B firmware from l4t-r35.7.0
- amd_pmf: Update AMD PMF TA Firmware for 1AH_M80H
- amlogic: Add S4 video decoder firmware
- ASoC: tac5572: Add Firmware files for tac5572
- ath11k: WCN6855 hw2.0@nfa765: update to WLAN.HSP.1.1-05305-QCAHSPSWPL_V1_V2_SILICONZ_IOE-1
- ath11k: WCN6855 hw2.0: update to WLAN.HSP.1.1-03125-QCAHSPSWPL_V1_V2_SILICONZ_LITE-3.6510.45
- mediatek: mt8195: update SCP firmware to v2.0.30178
- qcom: relicense selected firmware under LICENSE.qcom-3
- qca: Update Bluetooth WCN6750 1.1.3-00106 firmware to 1.1.3-00107
- amdgpu: DMCUB updates for various ASICs
- rtl_bt: Update RTL8723D BT USB firmware to 0x92B8_07C7
- rtl_bt: Add firmware and config files for RTL8723D BT UART
- iwlwifi: add Bz/Sc FW for core24.90-57 release
- iwlwifi: Add Bz/Fm firmware for core24.90-60 release
- iwlwifi: Add Hr/Gf firmware for core24.90-57 release
- iwlwifi: update ty/So/Ma firmwares for core24.90-57 release
- iwlwifi: Add cc/Qu/QuZ firmwares for core24.90-57 release
- Revert "iwlwifi: Add cc/Qu/QuZ firmwares for core24.90-60 release"
- Revert "iwlwifi: update ty/So/Ma firmwares for core24.90-60 release"
- Revert "iwlwifi: Add Hr/Gf firmware for core24.90-60 release"
- Revert "iwlwifi: Add Bz/Fm firmware for core24.90-60 release"
- Revert "iwlwifi: add Bz/Sc FW for core24.90-60 release"
- qcom: update LPAICP firmware for shikra platform
- mediatek MT7921: update bluetooth firmware to 20261207091133
- rtw89: 8852c: update fw to v0.27.138.3
- update firmware for MT7921 WiFi device
- Update AMD cpu microcode
- i915: Xe3LPD_3002 DMC v2.33
- Add Dell ISH firmware 582.7827.1 for Intel Nova Lake-H systems.
- Add Dell ISH firmware 581.7787.0 for Intel Panther Lake systems.
- rtw88: add rtw8189e_fw.bin symlink to rtlwifi/rtl8188eufw.bin
- qcom/x1e80100: link firmware for the X1E001DE Devkit
- i915: Xe3LPD DMC v2.38
- ice: update DDP package to 1.3.59.0
- add firmware for MT7928 WiFi device
- qcom: update ADSP firmware for maili platform
- cirrus: cs35l41: Add firmware and tuning for Lenovo Legion 7i 16IAX7
- amdgpu: DMCUB updates for various ASICs
- Update HP ISH firmware for Panther Lake
- mediatek MT7928: Add bluetooth firmware for MT7928 BT
- qcom: update ADSP1 firmware for nord platform
- update firmware for MT7922 WiFi device
- mediatek MT7922: update bluetooth firmware to 20261202143719
- intel/ish: Add Lenovo ISH firmware for ThinkPad T14s 2-in-1 Gen 2
- qcom: update ADSP, CDSP firmware for hawi platform
- update firmware for qat_4xxx/qat_402xx devices
- ath10k: WCN3990: hw1.0: update shikra/wlanmdsp.mbn to WLAN.HL.3.3.7.c5-00282
- Upstream amdnpu npu3 firmwares
- Add Turin Dense SEV Firmware blob symlink
- Fix typos in AMD SEV firmware README
- amd-sof: Add ACP 7.F SOF topology link for RT766
- qcom: Update qdsp6sw firmware for shikra platform
- mediatek MT7925: update bluetooth firmware to 20261126113256
- arm: mali-vpu: add H.264 decoder firmware
- update firmware for MT7925 WiFi device
- contrib: detect the version of the Qualcomm USB4 router firmware
- qcom: fix the version of the X1E80100 USB4 router firmware
- qcom: Add X1E80100 USB4 router firmware
- ath12k: WCN7850 hw2.0: update board-2.bin
- ath12k: QCC2072 hw1.0: update board-2.bin
- qcom: Add Glymur USB4 router firmware
- intel/ish: Link HP Panther Lake ISH for ZBook 8 G2i 16
- amdgpu: DMCUB updates for DCN401
- qcom: sync audioreach firmwares from v1.0.6 build
- rtl_bt: Update RTL8852B/BD BT USB FW to 0x42B4_F01B/0x42B4_F109

* Tue Nov 24 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20261124-1
- Update to 20261124
- morsemicro: add 2.2.3 firmware for mm8108
- cirrus: Add firmware for Cirrus CS35L57/CS42L45 SDCA codec for some Lenovo laptops
- intel: Update ibt-00a0-01a1-pci.ddc for BE211 - Whale Peak2 (WhP2)
- qcom: update ADSP firmware for sm8750 platform
- qcom: update ADSP, CDSP firmware for eliza platform
- qcom: update CDSP/qdsp6sw/LPAICP firmware for shikra platform
- qcom: add SOCCP firmware for glymur platform
- xe: Update NVL GSC to v108.0.0.1242
- cirrus: cs35l57: Add firmware for Cirrus Amps for some Dell products
- cirrus: cs42l45: Update CS42L45 SDCA codec firmware for Dell laptops
- intel_vpu: Add NPU60xx firmware and update NPU37xx/40xx/50xx firmware
- i915: Xe3p_LPD DMC v2.44
- Update firmware for Intel BlazarI/BlazarU/BlazariFmp/BlazaruFmpArl/BlazaruHrpGfp core
- Update firmware for Intel Magnetar/Solar/Scorpius/Scorpius2/ScorpiusGfp core
- Bluetooth: btusb: Update Qualcomm WCN685x 2.0 firmware to 2.0.0-00634
- Bluetooth: btusb: Update Qualcomm QCC2072 firmware to ORNE.1.1.0.c1-00038
- amd_pmf: Update AMD PMF TA Firmware for 1AH_M80H
- intel/ish: Link HP Panther Lake ISH firmware for ZBook 8 G2i 14
- amdgpu: Add compatibility links for GC 11.7.0/11.7.1 IMU firmware
- amdgpu: add various alternate-signed firmware
- amdgpu: add various firmware
- amdgpu: update pre-production firmware
- amdgpu: DMCUB updates for various ASICs
- brcm: add AP6356S NVRAM link for graperain g3568-v2
- aic: Add AIC8800D80N Wi-Fi firmware and user configurations
- Add firmware for awinic AW88399 SmartK AMP
- cirrus: cs35l54: Add firmware for Cirrus Amps for an HP laptop
- cirrus: cs35l57: Add firmware for Cirrus Amps for an ASUS laptop
- whence: add missing links for cs35l56 firmware files
- qca: QCA61x4 USB: Link 00000201 firmware to the 00000200 files
- xe: Add GuC 70.83.0 for CRI and NVL-P
- xe: Update GUC to v70.83.0 for DG2, MTL, LNL, BMG, PTL, NVL-S/U/H
- i915: Update GUC to v70.83.0 for DG2, MTL
- i915: Update GUC to v70.49.5 for TGL, ADL-P, DG1
- Rename multiple amdgpu files to have _p suffix
- qcom: add SOCCP firmware for nord platform
- qca: QCA61x4 USB: Replace duplicate NVM files with links
- qca: QCC2072: Replace duplicate firmware files with links
- QCA: Update Bluetooth firmware for QCC2072 UART interface: 1.1.0-00355 to 1.1.0-00391
- rtw89: 8852bt: update fw to v0.29.122.3
- rtw89: 8852b: update fw to v0.29.29.19
- iwlwifi: add Bz/Fm/Hr/Gf /cc/Qu/QuZ/Bz/Sc FW for core24.90-60 release
- iwlwifi: update ty/So/Ma firmwares for core24.90-60 release
- amd_pmf: Add AMD PMF TA Firmware v4 for 1AH_M80H
- amd-sof: Add ACP 7.F SOF topology for RT721
- amd-sof: Add ACP 7.F SOF firmware/topologies
- cirrus: cs35l63: Firmware for Lenovo laptops with SSID 2369 and 236a
- cirrus: cs35l57/cs42l45: Add CS42L45 SDCA/CS35L57 codec firmware for Lenovo laptops
- cirrus: cs35l56/cs42l45: Update CS42L49 SDCA/CS35L56 codec firmware for Dell laptops
- WHENCE: Link the Raspberry Pi 5B revD
- Bluetooth: btusb: Add firmware for Qualcomm multi-subsystem QCC2072
- cirrus: cs35l63/cs42l45: Add CS42L45 SDCA/CS35L63 codec firmware for Dell laptops
- mediatek: mt8188: update SCP firmware to v2.0.30090
- Update HPASS firmware for Qualcomm nord platform.
- qcom: add QUPv3 firmware for eliza
- realtek: rt1321: Add patch firmware of MCU for VA2
- iwlwifi: add Sc2/Wh FW for core24.70-99 release
- iwlwifi: add Sc2/Wh FW for core24.80-41 release
- iwlwifi: update Sc/Wh FW for core102
- qcom: Update the ThinkPad T14s G6 CDSP
- Add Dell ISH firmware 582.7822.0 for Intel Nova Lake-H systems.
- Update firmware file for Intel Scorpius2 core
- intel-ipu6: Add firmware binary for IPU8
- intel-ipu6: Support IPU 7 and later as well
- rtw89: 8852c: update fw to v0.27.138.1
- ath11k: QCA2066 hw2.1@nfa725: add to WLAN.HSP.1.1.c6-00302-QCAHSPSWPL_V1_V2_SILICONZ_LITE-1
- ath11k: QCA2066 hw2.1: update board-2.bin
- qcom: vpu: Update video firmware binary for Kaanapali
- amdgpu: DMCUB updates for various ASICs
- mediatek MT7922: update bluetooth firmware to 20261027203403
- update firmware for MT7922 WiFi device
- qcom: update Rubik Pi 3 ADSP firmware
- xe: Add GSC 108.0.0.1211 for NVL
- wilc1000: update WILC1000/WILC3000 firmware to v16.5.2
- copy-firmware: allow partial installations
- amdgpu: DMCUB updates for DCN42
- nxpwifi: add firmware for IW610 WiFi device
- QCA: Update Bluetooth QCA2066 firmware to 2.1.0-00680
- WHENCE: fix version string for QCA2066 firmware
- ath10k: WCN3990: hw1.0: update shikra/wlanmdsp.mbn to WLAN.HL.3.3.7.c5-00226
- qcom: sync audioreach firmwares from v1.0.5 build
- qcom: Add gpu firmwares for Nord chipset
- contrib: detect the Bluetooth firmware format by its path
- qcom:x1e80100: Support for Lenovo Yoga Slim7 Snapdragon platform CDSP
- mediatek MT7925: update bluetooth firmware to 20261016233221
- update firmware for MT7925 WiFi device

* Mon Oct 19 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20261019-1
- Update to 20261019
- rockchip: add PCIe3 PHY firmware for snps-pcie3
- Update ADSP firmware for Qualcomm qcs615 platform.
- Revert "amdgpu: update GC 11.0.0 firmware"
- amdgpu: a LOT of updates for various ASICs
- amdgpu: DMCUB updates for various ASICs
- rtw89: init board_elm.bin with stuffs for board ID 1
- rtw89: 8922d: update fw 0.35.119.3 with format suffix -1
- rtw89: 8922d: update fw 0.35.115.2
- wfx: update to firmware 3.18
- nvidia: Update and add missing firmware files for Tegra SoCs
- qcom:Update qdsp6sw firmware for shikra platform
- aic: Add AIC8800D80 Bluetooth and Wi-Fi firmware
- qcom: update HPASS firmware for nord platform
- amdgpu: DMCUB updates for various ASICs
- amdgpu: update gc 11.0.1 and 11.0.4 firmware
- qcom: update LPAICP firmware for shikra platform
- ath12k: WCN7850 hw2.0: update board-2.bin
- panthor: Add initial firmware for Architecture 14.8 Arm Mali GPU
- qcom: update ADSP firmware for glymur platform
- cirrus: cs35l41: Add firmware and tuning for Lenovo Thinkbook laptops
- cirrus: cs35l63: Add firmware for Cirrus CS35L63 for various Dell laptops
- cirrus: cs42l45: Add CS42L49 SDCA codec firmware for Dell laptops
- qcom: fix qcs8300 gpdspr.jsn symlink target
- qcom: update ADSP firmware for x1e80100 platform
- Update firmware for Intel Solar/Magnetar/Blazar*/Scorpius/ScorpiusGfp core
- cirrus: cs35l57 cs35l63: Add firmware for some Dell laptops
- WHENCE: add SPDX license references for non-standard license texts
- WHENCE: add initial SPDX identifiers
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for a Dell laptop
- cirrus: cs35l41: Add support for Lenovo Yoga Slim 7 Carbon 14ACN6
- Add ISH firmware files for Intel Nova Lake-H/S platforms
- qcom: add ADSP firmware for eliza platform
- qcom: update ADSP firmware for hawi platform
- QCA: Add QCA2066 Bluetooth firmware hpnv21g.30c
- QCA: Update Bluetooth QCA2066 firmware to 2.1.0-00653
- Revert "qcom: update ADSP firmware for qcs615 platform"
- qcom: Add gpu firmwares for Hawi and Maili chipsets
- qcom: update Rubik Pi 3 ADSP firmware
- cirrus: cs35l56: Correct firmware instances for 103c8c52 and 103c8c53
- qcom: vpu: add Gen2 firmware binary for Hawi/Maili
- Update AMD cpu microcode
- iwlwifi: add Bz/Sc FW for core24.80-41 release
- iwlwifi: Update Bz/Fm firmware for core24.80-41 release
- iwlwifi: Add Hr/Gf firmware for core24.80-41 release
- iwlwifi: update ty/So/Ma firmwares for core24.80-41 release
- iwlwifi: Add cc/Qu/QuZ firmwares for core24.80-41 release
- mwifiex: add IW416 firmware
- ath12k: WCN7850 hw2.0: update board-2.bin
- ath12k: QCC2072 hw1.0: update board-2.bin
- ci: add Qualcomm firmware version diff MR comment job
- qcom: sdx61: add missing firmware version
- qcom: sdx35: add missing firmware version
- qcom: aic100: add missing firmware versions
- qcom: qdu100: add missing firmware versions
- qcom: sdm845: add missing modem firmware version
- qcom: x1e80100: add missing Dell XPS 13 9345 DSP versions
- qcom: add missing Adreno ZAP shader versions
- qcom: use the WHENCE version format for the x1e80100 video firmware
- qca: separate the WCN685x uart firmware revisions
- qca: group the QCA61x4 USB firmware files
- qca: drop duplicate version lines
- qca: fix the version of the QCA6698 Bluetooth firmware
- qca: fix the version of the WCN785x USB firmware
- qcom: fix the version of the a660 GMU firmware
- qcom: fix the version of the Eliza SQE microcode
- qcom: fix the version of the QCS615 ZAP shader
- qcom/shikra: link WiFi firmware from the ath10k subdir
- Revert "amdgpu: update GC 11.0.0 firmware"
- Revert "amdgpu: update GC 11.0.0 firmware"
- amdgpu: DMCUB updates for various ASICs
- intel: Update ibt-00a0-01a1-pci.ddc for BE211 - Whale Peak2 (WhP2)
- ath11k: WCN6855 hw2.0: update board-2.bin
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- qcom: add CDSP firmware for hawi platform
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- cirrus: cs35l63: Add Cirrus CS35L63 firmware mappings for some Dell laptops
- QCA: Update Bluetooth firmware for QCC2072 UART interface: 1.1.0-00340 to 1.1.0-00355

* Wed Sep 16 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260916-1
- Update to 20260916
- Update to license field for current redist license string
- Split out Intel VPU firmware
- A lot of AMDGPU reverts/partial revert and updates
- qcom: add ADSP firmware for maili platform
- intel_vpu: Update NPU firmware
- rtl_nic: add firmware rtl8261d.bin for RTL8261d
- qcom: vpu: add Gen2 firmware binary for sc8280xp
- qcom/sdm845: Let SHIFT6mq use the provided Wi-Fi firmware
- WHENCE: add missing symlink for TaiqiCat (TQC) A01
- ath10k: WCN3990: hw1.0: add shikra firmware files
- cirrus: cs35l57: Add firmware for Cirrus Amps for a Lenovo laptop

* Sat Sep 12 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260910-2
- Split out Intel Bluetooth into subpackage
- Fix location of Intel Xe GPU firmware

* Thu Sep 10 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260910-1
- Update to 20260910
- cirrus: cs35l56: Update firmware for Cirrus Amps for some HP laptops
- qcom: Update ADSP firmware for sa8775p platform
- cs35l56: Add non-spkid firmware names for Thinkbook 16P Gen6 (17AA3921)
- QCA: Add Bluetooth firmware for WCN7750 on Maili platform
- qcom: point qcs8300 firmawre to sa8775p instance
- qcom: update ADSP firmware for qcs615 platform
- qcom: Add ADSP firmware for sc8280xp-radxa-dragon-q8b
- qcom: vpu: Update video firmware binary for Glymur
- qcom: sdm845: Add GPU firmware for SHIFT6mq
- qcom: Update ADSP firmware for QCM6490 platform
- amdgpu: DMCUB updates for various ASICs
- cirrus: Version and cleanup of SDCA FW files
- cirrus: cs35l41: Add Firmware for ASUS Zenbook Laptop using CS35L41 HDA
- QCA: Add Bluetooth firmware hmtnv20.b201/b202 for WCN7850 on Nord platform
- ath12k: QCC2072 hw1.0: update to WLAN.COL.1.0.c2-00277-QCACOLSWPL_V1_TO_SILICONZ-1
- [cypress]: Update firmware for cyfmac43455 SDIO
- QCA: Update Bluetooth QCA6698 firmware to 2.1.2-00079
- amdgpu: DMCUB updates for various ASICs
- amdgpu: add VCN 5.3.0 firmware
- qcom: update CDSP firmware for x1e80100 platform
- qcom: add QUPv3/HPASS/NSP firmware for nord
- Update firmware file for Intel BlazarIW/BlazarU/Scorpius core
- qcom/sa8775p: update signature on cdsp1 firmware
- cirrus: cs35l54: Add Cirrus CS35L54 firmware mappings for an HP laptop
- Upload firmware for tas2573 stereo
- intel: avs: Add AudioDSP base firmware for LKF platforms
- intel: avs: Update AudioDSP firmware for APL-based platforms
- intel: avs: Update AudioDSP firmware for SKL-based platforms
- intel: catpt: Update AudioDSP firmware for BDW platforms
- mediatek MT7925: update bluetooth firmware to 20260813113236
- update firmware for MT7925 WiFi device
- copy-firmware: Do not fail without GNU parallel
- QCA: Update Bluetooth WCN3988 firmware 2.1.5.c5-00042 to 2.1.5.c5-00060
- amdgpu: add a number of new firmwares
- amdgpu: DMCUB update for DCN314
- qca: Update Bluetooth QCC2072 UART interface firmware from 1.1.0-00295 to 1.1.0-00340
- iwlwifi: add Hr/Gf/Bz/Sc FW for core24.70-49 release
- iwlwifi: update cc/Qu/QuZ/ty/So/Ma firmwares for core24.70-49 release
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Samsung laptops
- cirrus: cs42l45: Add new SSIDs for Dell laptops
- cirrus: cs35l56: Add firmware for Cirrus Amps for an ASUS laptop
- cirrus: cs35l56: Add Cirrus CS35L56 firmware mappings for some Dell laptops
- WHENCE: Move qcom qcdxkmsuc8[23]80.mbn firmwares to Adreno section
- WHENCE: Separate qcom SoC remoteproc firmwares
- amdgpu: DMCUB updates for various ASICs
- Revert "amdgpu: update GC 10.3.6 firmware"
- qcom: add CDSP firmware for eliza platform
- qcom: vpu: add Gen2 firmware binary for Eliza
- ath12k: QCC2072 hw1.0: update to WLAN.COL.1.0.c2-00228-QCACOLSWPL_V1_TO_SILICON-1
- cirrus: cs35l63: Add Cirrus CS35L63 firmware mappings for some Dell laptops

* Fri Aug 14 2026 Stephen Gallagher <sgallagh@redhat.com> - 20260810-2
- Allow building on systems lacking 'parallel`, such as Fedora ELN

* Tue Aug 11 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260810-1
- Update to 20260810
- amdgpu: numerous firmware updates
- update firmware for MT7922 WiFi device
- morsemicro: add firmware for mm8108 support
- ath10k: WCN3990 hw1.0: update board-2.bin
- Update firmware for an8811hb 2.5G ethernet phy
- xe: Update GUC to v70.72.1 for BMG, LNL, PTL, NVL-S
- mediatek MT7922: update bluetooth firmware to 20260724143815
- airoha: update AN7583 NPU firmwares to version 0.5
- qcom: Add gpu firmwares for Eliza chipset
- cirrus: cs35l57: Add firmware for Cirrus Amps for some Samsung laptops
- rtw89: 8922d: add fw 0.35.113.2
- qcom: venus-5.4: fix vp9 decoder assertion failure
- qla2xxx: Add ql2900_fw.bin firmware for 29xx adapters
- qcom: Update qdsp6sw firmware for shikra platform
- amdgpu: DMCUB updates for various ASICs
- intel_vpu: Update NPU firmware
- qcom: Update DSP firmware for qcs8300 platform
- tas2783: Add firmware for new soundwire devices
- rtw88: add firmware v41.0.0 for RTL8723B
- Update AMD cpu microcode
- Add firmware file for Intel BlazarIW
- Update firmware file for Intel BlazarI/BlazarU/Scorpius core
- amdgpu: DMCUB updates for various ASICs
- qcom: add ADSP firmware for hawi platform
- powervr: add firmware for Imagination Technologies BXM-4-64 GPU
- qcom: Update DSP firmware for sa8775p platform
- xe: Release GuC firmware for NVL-S
- cirrus: cs35l56: Update firmware for the ASUS UX5406SA
- qcom: vpu: add Gen2 firmware binary for Purwa
- cirrus: cs42l45: Update CS42L45 SDCA codec firmware for Dell laptops
- QCA: Add Bluetooth firmware for WCN6855 ROM 1.0
- iwlwifi: add Bz/Sc/Hr/Gf FW for core24.60-33 release
- iwlwifi: update ty/So/Ma/cc/Qu/QuZ firmwares for core24.60-33 release
- cirrus: cs35l56: Add firmware for Cirrus Amps for a few Dell laptops
- ueagle-atm: sadly drop unlicensed files
- qcom: sync audioreach firmwares from v1.0.4 build
- QCA: Update Bluetooth QCA6698 firmware to 2.1.2-00072
- amdgpu: DMCUB updates for various ASICs
- tas2781: Add firmware for new HP projects
- rtw89: 8852a: add TX power track R34
- Update AMD SEV firmware
