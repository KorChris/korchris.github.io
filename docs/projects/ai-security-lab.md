# AI Security Lab

로컬 Linux 환경에서 직접 구현하고 테스트하는 보안 도구 및 AI 보안 실험 저장소입니다.

- **Repository (비공개):** [KorChris/ai-security-lab](https://github.com/KorChris/ai-security-lab)
- **Status:** 환경 구축 완료 · 2026년 12월 12일부터 24주 과정 진행

## 학습 기록 { #learning-log }

### 2026-12-12 · DAY 1 완료: OS 기초와 Linux 파일 권한

WSL에서 테스트 파일의 권한을 `644 → 600 → 700`으로 바꾸고, `ls -l`로 소유자·그룹·기타 사용자의 권한을 확인했습니다. Python 권한 검사기로는 `644`에서 경고가 뜨고 `600`에서 사라지는 것을 직접 확인했습니다. 경고가 떴다고 모두 고칠 필요는 없고, 파일의 용도에 따라 판단해야 한다는 점도 배웠습니다.

다음 주제: Linux 파일 소유권과 그룹.
