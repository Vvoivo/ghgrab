%define _unpackaged_files_terminate_build 1

Name: ghgrab
Version: 2.3.1
Release: alt1
Summary: Browse and download files from Git repositories
License: MIT
Group: Networking/File transfer
URL: https://ghgrab.readthedocs.io/en/latest/
VCS: https://github.com/abhixdd/ghgrab

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%description
A terminal tool for browsing and downloading files and directories
from GitHub, GitLab, Codeberg, Gitea, and Forgejo repositories.
It retrieves selected items without cloning the entire repository.

%prep
%setup -a 1 -q
%rust_prep

%build
export NPROCS=1
%rust_build

%install
%rust_install

%check
export NPROCS=1
export RUST_TEST_THREADS=1
%rust_test

%files
%_bindir/%name
%doc README.md LICENSE

%changelog
* Thu Dec 10 2026 Mikhail Kotyukhov <legend@altlinux.org> 2.3.1-alt1
- Initial build for Sisyphus.
