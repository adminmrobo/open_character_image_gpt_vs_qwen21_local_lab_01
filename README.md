# 같은 장면, GPT 1장과 로컬 Qwen 4장

같은 장면을 GPT와 로컬 Qwen-Image-2.1이 각각 그린 원본을 짝지어 공개합니다. 캐릭터는 연구실이 만든 ref로 알려 주었고, **스타일 조건값은 따로 주지 않은 기본 비교**입니다. 비상업 연구용 자료이고, **이미지는 모두 AI로 만들었습니다.** 등장인물은 모두 가상의 20세 이상 성인입니다.

**웹페이지로 보기: https://adminmrobo.github.io/open_character_image_gpt_vs_qwen21_local_lab_01/**

> 상태: v0.2 (2026-12-29). 전체를 먼저 올리고 차례로 고칩니다. 아래 [수정 우선순위](#수정-우선순위)를 봐 주세요.

## 구성
| | 장면 | GPT 원본 | 로컬 Qwen 원본 |
|---|---|---|---|
| 한 사람 장면 | 301 | 301장 | 1,204장 (하루·시아·모아·작화선생) |
| 여러 사람 장면 | 9 | 9장 | 9장 (GPT와 같은 캐릭터 조합) |
| **합계** | **310** | **310장** | **1,213장** (공개 1,197장, 비공개 16장) |

## 만든 방법
| 단계 | GPT 원본 | 로컬 Qwen 원본 |
|---|---|---|
| 장면 받기 | 참고 그림을 직접 봄 | `qwen3-vl:8b-instruct`가 참고 그림을 읽고 글로 씀 |
| 글 | AI 도구로 쓴 공통 지시문. 캐릭터와 옷 문장만 장면에 맞게 바뀜 | 로컬이 쓴 글. 도구가 캐릭터 설명 한 문장을 붙이고 일부 낱말을 바꿈 |
| 그리기 | GPT 이미지 생성 | Qwen-Image-2.1, 25단계, LoRA 없음 |
| 캐릭터 ref (연구실이 만듦) | 얼굴 시트와 전신 시트 2장(긴바지, 세 방향). 한 장면(`o158`)만 얼굴 시트만 줌 | 정면 그림 1장. 화면 범위에 따라 전신(반바지) 1,160장, 얼굴 44장, 여러 명을 모은 그림 9장 |
| 스타일 | 샘플 그림의 선, 명암, 색감을 따르라고 지시. 조건값은 따로 없음 | 글 속에 화풍 문장. 조건값은 따로 없음 |

장면을 정할 때 쓴 샘플은 다른 사람이 공개로 올린 AI 생성 그림이라 이 저장소에 싣지 않습니다. 로컬의 ref 장수는 저장된 화면 범위 값과 실행 코드로 셌습니다.

### 캐릭터 기준 시트
캐릭터의 일관성을 위해 네 캐릭터의 기준 시트를 새로 제작했습니다. 시트는 얼굴과 전신으로 구성하고, 캐릭터마다 신체 비율을 정한 뒤 구도, 자세, 옷차림을 모두 같게 했습니다. 옷차림은 무늬 없는 회색 티셔츠와 긴바지로 하여 의상의 영향을 줄이고자 했습니다.

시험 생성에서 로컬 모델은 참고 이미지의 옷을 결과에 그대로 옮기는 경향을 보였고, 시트의 긴바지가 그리려는 의상과 겹치는 문제가 생겼습니다. 이에 로컬용 전신은 얼굴, 체형, 자세를 유지한 채 하의만 짧은 반바지로, 신발은 맨발로 바꾸어 모든 장면에 동일하게 썼습니다.

**두 모델의 ref는 같은 캐릭터 시트입니다. 다른 것은 전신의 하의와 신발뿐입니다.** 아래 전신 그림에서 청록색으로 표시한 곳만 다릅니다. 표시는 설명용으로 덧그린 것이고, 실제로 준 그림은 `refs/` 폴더에 있습니다.

| | 얼굴 (두 모델에 같은 그림) | 전신 · GPT (긴바지, 운동화) | 전신 · 로컬 (반바지, 맨발) | GPT에 준 원본 시트 |
|---|---|---|---|---|
| 하루 | <img src="refs/qwen21/haru_face.webp" width="150" alt="하루 얼굴"> | <img src="assets/refdiff/haru_gpt.webp" width="100" alt="하루 전신, 긴바지"> | <img src="assets/refdiff/haru_local.webp" width="100" alt="하루 전신, 반바지"> | [얼굴 세 방향](refs/gpt/haru_face_sheet.webp)<br>[전신 세 방향](refs/gpt/haru_body_sheet.webp) |
| 시아 | <img src="refs/qwen21/sia_face.webp" width="150" alt="시아 얼굴"> | <img src="assets/refdiff/sia_gpt.webp" width="100" alt="시아 전신, 긴바지"> | <img src="assets/refdiff/sia_local.webp" width="100" alt="시아 전신, 반바지"> | [얼굴 세 방향](refs/gpt/sia_face_sheet.webp)<br>[전신 세 방향](refs/gpt/sia_body_sheet.webp) |
| 모아 | <img src="refs/qwen21/moa_face.webp" width="150" alt="모아 얼굴"> | <img src="assets/refdiff/moa_gpt.webp" width="100" alt="모아 전신, 긴바지"> | <img src="assets/refdiff/moa_local.webp" width="100" alt="모아 전신, 반바지"> | [얼굴 세 방향](refs/gpt/moa_face_sheet.webp)<br>[전신 세 방향](refs/gpt/moa_body_sheet.webp) |
| 작화선생 | <img src="refs/qwen21/teacher_face.webp" width="150" alt="작화선생 얼굴"> | <img src="assets/refdiff/teacher_gpt.webp" width="100" alt="작화선생 전신, 긴바지"> | <img src="assets/refdiff/teacher_local.webp" width="100" alt="작화선생 전신, 반바지"> | [얼굴 세 방향](refs/gpt/teacher_face_sheet.webp)<br>[전신 세 방향](refs/gpt/teacher_body_sheet.webp) |

GPT에는 세 방향이 그려진 시트를 그대로 주었고, 로컬에는 그 시트에서 정면만 잘라 주었습니다. 여러 사람 장면에서는 전신을 한 장에 모은 [하루 · 모아](refs/qwen21/haru_moa_group_shorts.webp), [하루 · 모아 · 시아](refs/qwen21/haru_moa_sia_group_shorts.webp) 그림을 주었습니다.

스타일 조건값을 따로 준 비교는 [이미지 생성 비교 갤러리](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/)에 있습니다. 두 자료는 샘플, 프롬프트, ref가 달라 점수를 직접 견줄 수 없습니다.

## 비교할 때 주의할 점
- **두 쪽의 프롬프트는 같지 않습니다.** GPT는 그림을 보고, 로컬은 글을 거쳐 그렸습니다. 모델의 실력만 견준 자료가 아닙니다.
- **캐릭터 ref는 같은 시트지만 하의가 다릅니다.** GPT는 긴바지, 로컬은 반바지입니다. 또 GPT는 얼굴과 전신 시트 2장을, 로컬은 정면 1장을 받았습니다. 하의 길이와 다리 노출의 차이는 모델만의 차이로 해석하지 않습니다.
- **화면 범위를 다르게 읽었습니다.** GPT 원본의 라벨은 310장 중 117장이 전신인데, 로컬은 샘플을 1,213장 중 1,166장에서 전신으로 읽었습니다. 그래서 전신이 아닌 장면에도 대부분 전신 ref가 들어갔습니다.
- 로컬 58장의 글에는 치마 아래에 짧은 반바지를 입는다는 문장을 더했습니다.
- **옷 지시가 다른 장면이 132개입니다.** 옷을 비교할 때는 `pairs.csv`에서 옷 조건이 "같음"인 178장면만 쓰세요.
- 그중 36장면은 양쪽 모두 학교 옷을 성인 일상복으로 바꾸게 했습니다. GPT에는 옷의 종류와 길이까지 적었고 로컬에는 짧게만 적었습니다. 로컬이 쓴 글에는 원래 옷이 대부분 그대로 남았습니다.
- GPT 이미지는 시드를 고정할 수 없습니다. 로컬은 시드를 프롬프트와 함께 적었습니다.

## 담긴 것
| 위치 | 내용 |
|---|---|
| `originals/gpt/` | GPT 원본 310장. 파일 이름은 `장면_캐릭터.webp` |
| `originals/qwen21/` | 로컬 Qwen 원본 1,197장 |
| `refs/gpt/`, `refs/qwen21/` | 두 모델에 준 캐릭터 ref. GPT용 시트 8장과 그 전신 시트의 정면을 자른 비교용 그림 4장, 로컬용 정면 그림 8장과 여러 명을 모은 그림 2장 |
| `pairs.csv` | 장면마다 GPT 그림과 로컬 그림의 짝, 공개 여부, 옷 조건 |
| `prompts/gpt/`, `prompts/qwen21/` | 실제로 쓴 프롬프트. 로컬은 시드와 설정 포함(비공개 16장의 글도 있음) |
| `labels/gpt/`, `structure/gpt/` | GPT 원본의 라벨과 구조도(동작, 구도). [img_maker_lab](https://github.com/adminmrobo/img_maker_lab)에서 가져옴 |
| `index.html`, `data/`, `assets/` | 웹페이지 |
| `tools/` | 자료와 페이지를 만드는 코드 |

## 수정 우선순위
| 순위 | 할 일 | 대상 |
|---|---|---|
| 1 | 글자나 상표가 나온 그림을 고치거나 계속 비공개로 두기 | 16장 (`o029`, `o038`, `o062`, `o231`) |
| 2 | 다른 캐릭터의 머리 장식이 섞인 그림 확인 | 지금까지 찾은 것 13장 (`prompts/qwen21`의 `note`). 전부 살펴본 것은 아님 |
| 3 | 옷에 상표처럼 보이는 무늬가 있는 그림 확인 | `o205` |
| 4 | GPT와 옷 지시가 다른 장면을 어떻게 다룰지 정하기 | 132장면 |
| 5 | 로컬 그림의 라벨과 구조도 만들기 | 1,213장 |

### 끝난 일
- 2026-12-29: 두 모델에 준 캐릭터 ref를 싣고, 만든 방법과 주의할 점을 바로잡음. 웹페이지 구성을 이미지 생성 비교 갤러리에 맞춤
- 2026-12-29: 줄여서 올렸던 로컬 그림 1,029장을 생성한 크기 그대로의 그림으로 바꿈

## 이용 조건
| 대상 | 조건 |
|---|---|
| 라벨, 구조도, 프롬프트, 문서 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ko) |
| 코드 | [MIT](LICENSE-CODE) |
| 이미지 | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ko). GPT 이미지는 OpenAI 약관에 따라 OpenAI와 경쟁하는 모델을 개발하는 데 쓸 수 없습니다. 로컬 이미지는 비상업 연구·평가용 라이선스의 Qwen-Image-2.1로 만들었습니다 |

캐릭터의 이름과 상표 권리는 위 조건으로 허락하지 않습니다.

글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
