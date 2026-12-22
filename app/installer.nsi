Unicode true
!include "MUI2.nsh"
!define APP "Wielki Quiz"
!define VER "1.2.0"
!define UKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\WielkiQuiz"
Name "${APP}"
OutFile "dist\WielkiQuiz-Instalator-${VER}.exe"
InstallDir "$LOCALAPPDATA\Programs\${APP}"
RequestExecutionLevel user
SetCompressor /SOLID lzma
BrandingText "${APP} ${VER}"
VIProductVersion "1.2.0.0"
VIAddVersionKey /LANG=1045 "ProductName" "${APP}"
VIAddVersionKey /LANG=1045 "FileDescription" "Instalator gry ${APP}"
VIAddVersionKey /LANG=1045 "FileVersion" "${VER}"
VIAddVersionKey /LANG=1045 "LegalCopyright" "Jakub Nawrot"
!define MUI_ICON "build\icon.ico"
!define MUI_UNICON "build\icon.ico"
!define MUI_ABORTWARNING
!define MUI_WELCOMEPAGE_TITLE "Instalacja gry ${APP}"
!define MUI_WELCOMEPAGE_TEXT "Gra planszowa z 20 000 pytań dla 1–6 graczy. Można grać na jednym komputerze albo przez internet ze znajomymi.$\r$\n$\r$\nInstalacja nie wymaga uprawnień administratora. Kliknij Dalej."
!define MUI_FINISHPAGE_RUN "$INSTDIR\${APP}.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Uruchom grę ${APP}"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Polish"
Section "Gra"
  SetOutPath "$INSTDIR"
  File /r "dist\win-unpacked\*"
  File /oname=logo.ico "build\icon.ico"
  Delete "$INSTDIR\icon.ico"
  WriteUninstaller "$INSTDIR\Odinstaluj.exe"
  CreateShortCut "$DESKTOP\${APP}.lnk" "$INSTDIR\${APP}.exe" "" "$INSTDIR\logo.ico" 0
  CreateDirectory "$SMPROGRAMS\${APP}"
  CreateShortCut "$SMPROGRAMS\${APP}\${APP}.lnk" "$INSTDIR\${APP}.exe" "" "$INSTDIR\logo.ico" 0
  CreateShortCut "$SMPROGRAMS\${APP}\Odinstaluj ${APP}.lnk" "$INSTDIR\Odinstaluj.exe"
  WriteRegStr HKCU "${UKEY}" "DisplayName" "${APP}"
  WriteRegStr HKCU "${UKEY}" "DisplayVersion" "${VER}"
  WriteRegStr HKCU "${UKEY}" "Publisher" "Jakub Nawrot"
  WriteRegStr HKCU "${UKEY}" "DisplayIcon" "$INSTDIR\logo.ico"
  WriteRegStr HKCU "${UKEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UKEY}" "UninstallString" '"$INSTDIR\Odinstaluj.exe"'
  WriteRegDWORD HKCU "${UKEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UKEY}" "NoRepair" 1
  ; odświeżenie ikon w Eksploratorze (nowa nazwa pliku ikony omija jego pamięć podręczną)
  System::Call 'shell32::SHChangeNotify(i 0x08000000, i 0, p 0, p 0)'
SectionEnd
Section "Uninstall"
  Delete "$DESKTOP\${APP}.lnk"
  RMDir /r "$SMPROGRAMS\${APP}"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "${UKEY}"
SectionEnd
