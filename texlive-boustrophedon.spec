%global tl_name boustrophedon
%global tl_revision 79090

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.0
Release:	%{tl_revision}.1
Summary:	A LaTeX package for boustrophedon typography
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/boustrophedon
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/boustrophedon.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/boustrophedon.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/boustrophedon.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
Requires(pre):	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package typesets text in boustrophedon style, alternating the
writing direction on each line. Have you ever wondered why most Western
languages are written left-to-right, while many Middle Eastern languages
are written right-to-left? Both conventions may seem arbitrary today --
but this was not always the case. In one of the earliest fully developed
alphabets, the Archaic Greek alphabet (from alpha and beta, hence
"alphabet"), writing was often performed boustrophedon, meaning "as the
ox turns in ploughing." Text was written left-to-right on one line, then
right-to-left on the next, with both the direction of the text and the
letterforms themselves mirrored accordingly. This method creates a
continuous flow of reading, as the reader does not need to jump back to
the start of each new line, but instead follows the text in a natural
back-and-forth motion. Reading takes some getting used to, but after a
while it becomes surprisingly natural.

%prep
%setup -q -c -a1 -a2
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/doc
%dir %{_datadir}/texmf-dist/source
%dir %{_datadir}/texmf-dist/tex
%dir %{_datadir}/texmf-dist/doc/latex
%dir %{_datadir}/texmf-dist/source/latex
%dir %{_datadir}/texmf-dist/tex/latex
%dir %{_datadir}/texmf-dist/doc/latex/boustrophedon
%dir %{_datadir}/texmf-dist/source/latex/boustrophedon
%dir %{_datadir}/texmf-dist/tex/latex/boustrophedon
%dir %{_datadir}/texmf-dist/doc/latex/boustrophedon/examples
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/CHANGELOG.md
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/LICENSE
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/NOTICE
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/README.md
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/boustrophedon.pdf
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/examples/boustrophedon_demos.pdf
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/examples/boustrophedon_demos.tex
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/examples/boustrophedon_template.pdf
%doc %{_datadir}/texmf-dist/doc/latex/boustrophedon/examples/boustrophedon_template.tex
%doc %{_datadir}/texmf-dist/source/latex/boustrophedon/boustrophedon.dtx
%doc %{_datadir}/texmf-dist/source/latex/boustrophedon/boustrophedon.ins
%{_datadir}/texmf-dist/tex/latex/boustrophedon/boustrophedon.sty
