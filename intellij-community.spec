# setting some global constants
%global appname intellij
# The actual executable name in /usr/bin
%global command_name intellij-community

# disable debuginfo subpackage
%global debug_package %{nil}
# Disable build-id symlinks to avoid conflicts
%global _build_id_links none
# don't strip bundled binaries
%global __strip /bin/true
# dont repack jars
%global __jar_repack %{nil}
# disable rpath checks
%define __brp_check_rpaths %{nil}
# do not automatically detect and export provides and dependencies on bundled libraries and executables
%global __provides_exclude_from %{_javadir}/%{name}/jbr/.*|%{_javadir}/%{name}/lib/.*|%{_javadir}/%{name}/plugins/.*
%global __requires_exclude_from %{_javadir}/%{name}/jbr/.*|%{_javadir}/%{name}/lib/.*|%{_javadir}/%{name}/plugins/.*

Name:          %{appname}-community
Version:       2026.3.2
Release:       1%{?dist}

Summary:       IntelliJ IDEA Community Edition
License:       Apache-2.0
URL:           https://www.jetbrains.com/idea/

# Source0: x86_64 binary
Source0:       https://github.com/JetBrains/intellij-community/releases/download/idea/%{version}/idea-%{version}.tar.gz


Source101:     %{name}.xml
Source102:     %{name}.desktop
Source103:     %{name}.metainfo.xml

BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib
BuildRequires: librsvg2-tools
BuildRequires: javapackages-filesystem

Requires:      hicolor-icon-theme
Requires:      javapackages-filesystem
Requires:      git

ExclusiveArch: x86_64

%description
IntelliJ IDEA Community Edition is the open source version of IntelliJ IDEA,
an IDE for Java, Kotlin, Groovy, and other programming languages.

%prep
# Standard setup for x86_64 single source
%setup -q -c

# Move contents from the versioned directory to the top level
# Glob 'idea-*' covers both 'idea-IC-...' and 'idea-2025...' patterns
mv idea-*/* .
mv idea-*/.* . 2>/dev/null || :
rmdir idea-*

# Removing trialware plugins or strict cleanup if needed
# rm -rf plugins/{...}

%install
# Installing application...
install -d %{buildroot}%{_javadir}/%{name}
cp -arf ./{bin,jbr,lib,plugins,build.txt,product-info.json} %{buildroot}%{_javadir}/%{name}/
if [ -d modules ]; then cp -arf ./modules %{buildroot}%{_javadir}/%{name}/; fi

# Fix permissions for executable scripts and binaries
chmod +x %{buildroot}%{_javadir}/%{name}/bin/*.sh
chmod +x %{buildroot}%{_javadir}/%{name}/bin/fsnotifier
if [ -f %{buildroot}%{_javadir}/%{name}/bin/restarter ]; then
    chmod +x %{buildroot}%{_javadir}/%{name}/bin/restarter
fi

# Installing icons...
install -d %{buildroot}%{_datadir}/pixmaps
if [ -f bin/idea.png ]; then
    install -m 0644 -p bin/idea.png %{buildroot}%{_datadir}/pixmaps/%{name}.png
elif [ -f bin/idea.svg ]; then
    install -m 0644 -p bin/idea.svg %{buildroot}%{_datadir}/pixmaps/%{name}.svg
fi

install -d %{buildroot}%{_datadir}/icons/hicolor/scalable/apps
if [ -f bin/idea.svg ]; then
    install -m 0644 -p bin/idea.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
fi

# Creating additional PNG icons on the fly...
if [ -f bin/idea.svg ]; then
    for size in 16 22 24 32 48 64 128 256; do
        dest=%{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps
        install -d ${dest}
        rsvg-convert -w ${size} -h ${size} bin/idea.svg -o ${dest}/%{name}.png
        chmod 0644 ${dest}/%{name}.png
        touch -r bin/idea.svg ${dest}/%{name}.png
    done
fi

# Installing metainfo...
install -d %{buildroot}%{_metainfodir}
install -m 0644 -p %{SOURCE103} %{buildroot}%{_metainfodir}/%{name}.metainfo.xml

# Installing launcher...
install -d %{buildroot}%{_bindir}
ln -s %{_javadir}/%{name}/bin/idea.sh %{buildroot}%{_bindir}/%{command_name}

# Installing desktop file...
install -d %{buildroot}%{_datadir}/applications
install -m 0644 -p %{SOURCE102} %{buildroot}%{_datadir}/applications/%{name}.desktop

# Installing mime package...
install -d %{buildroot}%{_datadir}/mime/packages
install -m 0644 -p %{SOURCE101} %{buildroot}%{_datadir}/mime/packages/%{name}.xml

%check
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/%{name}.metainfo.xml
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%license license/*
%doc build.txt NOTICE.txt
%{_javadir}/%{name}
%{_bindir}/%{command_name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/pixmaps/%{name}.*
%{_datadir}/mime/packages/%{name}.xml
%{_datadir}/icons/hicolor/*/apps/%{name}.*
%{_metainfodir}/%{name}.metainfo.xml

%changelog
* Thu Dec 17 2026 Ruan <ruan.barros@peppo.dev> - 2026.3.2-1
- Update the bin to 2026.3.2

* Thu Dec 3 2026 Ruan <ruan.barros@peppo.dev> - 2026.3.1-1
- Update the bin to 2026.3.1

* Fri Nov 6 2026 Ruan <ruan.barros@peppo.dev> - 2026.3-1
- Update the bin to 2026.3

* Fri Oct 30 2026 Ruan <ruan.barros@peppo.dev> - 2026.2.4-1
- Update the bin to 2026.2.4

* Wed Sep 16 2026 Ruan <ruan.barros@peppo.dev> - 2026.2.3-1
- Update the bin to 2026.2.3

* Wed Aug 5 2026 Ruan <ruan.barros@peppo.dev> - 2026.2.1-1
- Update the bin to 2026.2.1

* Fri Jul 17 2026 Ruan <ruan.barros@peppo.dev> - 2026.2-1
- Update the bin to 2026.2

* Thu Jun 2 2026 Ruan <ruan.barros@peppo.dev> - 2026.1.4-1
- Update the bin to 2026.1.4

* Thu Jun 4 2026 Ruan <ruan.barros@peppo.dev> - 2026.1.3-1
- Update the bin to 2026.1.3

* Fri May 15 2026 Ruan <ruan.barros@peppo.dev> - 2026.1.2-1
- Update the bin to 2026.1.2

* Thu Apr 23 2026 Ruan <ruan.barros@peppo.dev> - 2026.1.1-1
- Update the bin to 2026.1

* Wed Mar 25 2026 Ruan <ruan.barros@peppo.dev> - 2026.1-1
- Update the bin to 2026.1

* Tue Mar 17 2026 Ruan <ruan.barros@peppo.dev> - 2025.3.4-1
- Update the bin to 2025.3.4

* Mon Feb 23 2026 Ruan <ruan.barros@peppo.dev> - 2025.3.3-1
- Update the bin to 2025.3.3

* Sat Jan 24 2026 Ruan <ruan.barros@peppo.dev> - 2025.3.2-1
- Update the bin to 2025.3.2.1

* Wed Jan 14 2026 Ruan <ruan.barros@peppo.dev> - 2025.2.6-1
- Update the bin to 2025.2.6.1

* Thu Jan 8 2026 Ruan <ruan.barros@peppo.dev> - 2025.3.1.1-1
- Update the bin to 2025.3.1.1

* Wed Dec 24 2025 Ruan <ruan.barros@peppo.dev> - 2025.3.1-2
- Update desktop entry

* Sun Dec 21 2025 Ruan <ruan.barros@peppo.dev> - 2025.3.1-1
- Remove aarch64 support to simplify package, targeting only x86_64
- Init the package
