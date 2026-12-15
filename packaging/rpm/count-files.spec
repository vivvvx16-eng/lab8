Name:           count-files
Version:        1.0
Release:        1
Summary:        Script for counting files in a directory
License:        MIT
BuildArch:      noarch
Source0:        count-files-1.0.tar.gz

%description
A simple Bash script that counts files in a directory.

%prep

%setup -q

%build

%install
mkdir -p %{buildroot}/usr/bin
install -m 755 count_files.sh %{buildroot}/usr/bin/count_files

%files
/usr/bin/count_files

%changelog
* Tue Dec 15 2026 Student <student@example.com> - 1.0-1
- Initial package