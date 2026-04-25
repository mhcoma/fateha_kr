# fateha_kr
PC판 Fate/hollow ataraxia Remastered 한국어화 작업 시 사용하는 자동화 작업물입니다.

## 파일 구조
### 작업 중 디렉터리 구성
* `agesmktwotools`: 파일 복호화 툴.
* `bin ext`: bin 파일 추출 결과. (자동 생성)
* `bin merge`: bin 파일 패킹 전 임시파일. (자동 생성)
* `boot ext`: `boot.dat`, `smashboot.dat` 파일 추출 결과. (자동 생성)
* `dat ext`: dat 파일 추출 결과. (자동 생성)
* `dat merge`: dat 파일 패킹 전 임시파일. (자동 생성)
* `dat working`: dat 파일 작업 파일.
* `epk ext`: epk 파일 복호화 결과. (자동 생성)
* `epk merge`: epk 파일 암호화 결과. (자동 생성)
* `gui textures`: `root/data/fuzz/release/root/resident/gui/texures` 폴더 작업 파일.
* `imgs`: 모든 이미지 임시 추출.
* `mge works`: 미니게임 이미지 작업 파일.
* `old patch`: 구 한글패치 추출 파일.
* `output`: 한글패치 배포 파일 압축 전 구성. (자동 생성, 수동 파일 추가)
* `repack`: bin 파일 merge시킬 신규 파일들. (자동 생성, 수동 파일 추가)
* `script`: 작업용 스크립트 모음.
* `translation sheets`: 번역 시트. (수동 다운로드)
* `translation sheets backup`: 번역 시트 백업. (자동 생성)
* `txt for encrypt`: 번역 시트 내용 txt로 변환. (자동 생성)

### 스크립트
* `backup translation sheets.py`: 새 번역 다운로드 받기 전, `translation sheets` 내용을 현재 날짜 이름으로 백업.
* `check spell.py`: 정규식으로 맞춤법 맞지 않는 파일 체크.
* `compare macro.py`: 원문과 번역 파일의 매크로 불일치 결과를 `macro_mishmatch.json`으로 출력.
* `comapre.py`: 작업 중 동일 구조 디렉터리 비교할 때 사용.
* `convert png to webp.py`: fsn에서 작업한 gui용 png 파일을 그대로 사용할 시 webp로 변환
* `convert xlsx to txt.py`: `translation sheets`에 저장된 번역 시트를 `txt for encrypt`에 추출.
* `data sheet maker.py`: 프로젝트 최초 시작 시 원문과 중문 내용으로 번역 시트 파일 생성. 비 대사 전용.
* `decrypt epk.py`: `bin ext`의 epk 파일을 `epk ext`에 복호화.
* `deploy.py`: `deploy config.toml` 파일 내용 기반으로 `output` 내용 생성 및 압축.
* `encrypt epk.py`: `txt for encrypt`의 txt 파일을 `epk merge`에 암호화.
* `for copy paste.py`: 작업 중 잡다한 복붙 쉽게 하려고 만든 매크로.
* `hey.py`: gui용 파일 형식 변환 시도 연구. 미완성.
* `kr_utils.py`: 프로젝트 공통 스크립트.
* `ks text extractor.py`: ks 파일에서 매크로가 아닌 대사 영역만 추출.
* `match kag epk.py`: `pairs.json`에 epk 파일명과 시나리오명 쌍을 출력.
* `marge dat.py`: `dat repack`에 저장된 이미지들을 `dat ext`의 기존 파일과 합쳐 `dat merge`에 저장한 뒤, `merge pack.py`과 동일한 방식으로 패킹.
* `merge pack.py`: `repack`에 저장된 파일들을 `bin ext`, `boot ext`의 기존 파일과 합쳐 `bin merge`에 저장한 뒤 패킹.
* `move images.py`: `dat working`, `gui textures`, `mge working`에 작업한 한국어 이미지를 `dat repack`, `repack`에 복사.
* `parse dat fileinfo.py`: 기존 dat 파일의 fileinfo 내용을 `fi.json`에 추출. 해당 결과는 `merge dat.py` 과정에 필요.
* `print file list.py`: 번역 취합용 시트에 작성하기 위해 파일 목록을 `filenames.txt` 또는 `stdout`으로 출력.
* `rename ck to kr.py`: `dat working`에 기존에 `_ck`로 작성했던 한국어 파일을 `_kr`로 변경. 사용할 필요 없음.
* `resize images.py`: `gui textures`에 작업한 4x 이미지 기반으로 2x, 1x 이미지 생성.
* `sheet maker.py`: 프로젝트 최초 시작 시 원문과 중문 내용으로 번역 시트 파일 생성. 대사 전용.
* `tab to cr macro.py`: 구글 시트에서 작업 시, 탭 문자로 추출된 내용을 개행으로 변경하는 매크로.
* `unpack bin.py`: 원본 게임 파일에서 bin 파일 내용을 `bin ext`에 추출.
* `unpack dat.py`: `bin ext`의 dat 파일을 `dat ext`에 추출.

## 고정 작업 순서
### 번역 파일 취합
1. `backup translation sheets.py` 실행하여 기존 번역 시트 백업.
1. 구글 시트에서 번역 시트의 xlsx 파일 다운로드 받아 `translation sheets`에 저장.
1. `convert xlsx to txt.py` 실행하여 번역 시트에서 텍스트 추출.
1. `compare macro.py` 실행 후, `macro_mismatch.json`에서 매크로 불일치 결과 확인 후 수정. 이 때, 임의로 원문과 다르게 된 부분이 있으므로 감안하고 작업 진행.
1. `encrypt epk.py` 실행하여 번역 파일 암호화.

### 이미지 번역 결과 취합
1. `dat working`에 `_kr` 형식으로 한국어 파일 작업 완료.
1. `mge working`에 `_kr` 형식으로 한국어 파일 작업 완료.
1. `gui textures`에 `_ck` 형식으로 한국어 파일 작업 완료.
1. `move images.py`에서 필요에 따라 `move_dat()`, `move_mge()`, `move_gui_textures()` 실행.

### 최종 배포
1. dat 수정 사항이 있을 경우, `merge dat.py` 실행.
1. bin 수정 사항이 있을 경우, `merge bin.py` 실행.
1. `deploy config.toml`에 신규 버전에 대한 내용 작성.
1. `deploy.py` 실행.