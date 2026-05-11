# KIST 키워드 정규화 사전 (Thesaurus)

kist-finder가 자연어 질의를 KIST 인덱스의 키와 매칭하기 위해 사용하는 한·영 동의어·약어 사전.

## 형식

```yaml
- canonical: <kebab-case-en>
  ko: [<한글 표현들>]
  en: [<영문 표현들>]
  aliases: [<약어·관련어·표기 변형>]
  category: <도메인>
```

`canonical`은 kebab-case 정규형. `ko`/`en`/`aliases`/`canonical` 중 어느 form이 질의에 포함되면 해당 entry의 모든 form을 검색 키로 확장한다.

## 사전 (실 KIST 인덱스 빈도 기반)

```yaml
- canonical: quantum-mechanics
  ko: [양자역학, 양자 역학, 양자물리, 양자 물리]
  en: [quantum mechanics, quantum physics]
  aliases: [quantum optics, quantum information, quantum simulation, 양자정보, 양자광학, 양자시뮬레이션, qubit, 큐비트]
  category: physics

- canonical: quantum-computing
  ko: [양자컴퓨팅, 양자 컴퓨터, 양자 컴퓨팅, 양자컴퓨터]
  en: [quantum computing, quantum computer]
  aliases: [양자기술, 양자정보, quantum information technology, 양자 알고리듬]
  category: quantum

- canonical: quantum-communication
  ko: [양자통신, 양자 통신]
  en: [quantum communication, quantum communications]
  aliases: [QKD, 양자암호, quantum cryptography, quantum key distribution]
  category: quantum

- canonical: quantum-sensor
  ko: [양자센서, 양자 센서, 양자센싱]
  en: [quantum sensor, quantum sensing]
  aliases: [quantum metrology, 양자측정, nano NMR]
  category: quantum

- canonical: secondary-battery
  ko: [이차전지, 2차전지, 이차 전지, 리튬이온, 리튬이온 배터리]
  en: [secondary battery, rechargeable battery, lithium-ion battery, LIB]
  aliases: [음극재, 양극재, anode, cathode, 전해질, electrolyte, SEI, 배터리, battery, 전지]
  category: energy

- canonical: ai
  ko: [인공지능, 머신러닝, 딥러닝, 신경망, 대규모 언어모델, 데이터과학]
  en: [artificial intelligence, machine learning, deep learning, neural network, data science]
  aliases: [AI, ML, DL, LLM, AIX, NLP, 자연어처리, computer vision, 컴퓨터 비전]
  category: computing

- canonical: neuroscience
  ko: [신경과학, 뇌과학, 뇌인지, 뇌영상, 뇌질환]
  en: [neuroscience, brain science, neural circuit, brain mapping]
  aliases: [fMRI, 뇌-기계 인터페이스, BCI, 신경회로, 뇌-컴퓨터]
  category: life-science

- canonical: robotics
  ko: [로봇공학, 로봇, 지능형 로봇, 휴머노이드, 로봇 매니퓰레이션]
  en: [robotics, robot, humanoid, manipulation, locomotion]
  aliases: [HRI, human-robot interaction, 그리퍼, gripper, 자율주행, autonomous]
  category: engineering

- canonical: biomedical
  ko: [바이오메디컬, 의공학, 생체의료, 의료기기, 약물전달, 의약]
  en: [biomedical, medical engineering, drug delivery, biosensor]
  aliases: [천연물, natural product, 의약소재, pharmacology, 약리]
  category: life-science

- canonical: protein-structure
  ko: [단백질 구조, 단백질구조, 단백질 폴딩, 구조생물학]
  en: [protein structure, protein folding, structural biology]
  aliases: [AlphaFold, cryo-EM, 크라이오 EM, 단백질, protein, X-ray crystallography]
  category: life-science

- canonical: materials-science
  ko: [재료공학, 신소재, 나노소재, 그래핀, 2D 소재]
  en: [materials science, nanomaterials, graphene, 2D material]
  aliases: [nano, MoS2, MXene, 광전소재, 자성소재, magnetic material, 극한물성]
  category: materials

- canonical: photonics
  ko: [광전자, 광공학, 포토닉스, 광섬유, 광반도체]
  en: [photonics, optoelectronics, fiber optics, laser]
  aliases: [레이저, LED, metasurface, 단광자, single photon, 메타표면]
  category: physics

- canonical: catalyst
  ko: [촉매, 촉매과학, 전기촉매, 광촉매]
  en: [catalyst, catalysis, electrocatalyst, photocatalyst]
  aliases: [수전해, electrolysis, 수소 발생, 산소 발생, OER, HER]
  category: chemistry

- canonical: hydrogen-energy
  ko: [수소에너지, 수소경제, 수소, 수소생산, 연료전지]
  en: [hydrogen energy, hydrogen, fuel cell]
  aliases: [수전해, electrolysis, 수소저장, hydrogen storage, 그린수소, green hydrogen]
  category: energy

- canonical: climate-carbon
  ko: [기후, 기후변화, 탄소중립, 탄소 포집, 탄소순환, 환경, 대기]
  en: [climate, climate change, carbon neutral, carbon capture, CCUS, decarbonization]
  aliases: [기후탄소순환, 청정대기, 물자원순환, 환경기술, 기후환경]
  category: environment

- canonical: semiconductor
  ko: [반도체, 차세대 반도체, 메모리, 시스템반도체]
  en: [semiconductor, chip, memory, FinFET, EUV]
  aliases: [DRAM, NAND, 박막, thin film, 양자수송, quantum transport, 스핀소자, spin device]
  category: electronics

- canonical: natural-product
  ko: [천연물, 천연소재, 천연물 의약, 생약]
  en: [natural product, herbal medicine, phytochemistry]
  aliases: [한약, oriental medicine, 생약학, 식물대사체]
  category: life-science

- canonical: water-resource
  ko: [물자원, 수자원, 물자원순환, 수질]
  en: [water resource, water cycle, water quality]
  aliases: [water treatment, 정수, 폐수처리, wastewater]
  category: environment

- canonical: ai-strategy
  ko: [AIX, AIX 전략, AIX 서비스, AI 전략, AI 거버넌스]
  en: [AI strategy, AIX, AI transformation, AI governance]
  aliases: [데이터과학, data science, AI 보안, AI security]
  category: computing
```

## 운영 규칙

1. **추가**: 평가에서 substring-only로 잡힌 쿼리가 발견되면 canonical을 신설하거나 alias로 확장.
2. **충돌**: 동일 표현이 두 canonical에 매핑되면 인덱스 빈도가 큰 쪽 채택, 다른 형은 alias로 강등.
3. **정규형 규칙**: kebab-case, 영문 우선, 약어는 풀이형 채택(LIB → secondary-battery).
4. **related_canonicals(선택)**: 인접 분야 명시. 향후 fallback 검색용.

## Self-Test Cookbook (수동 확인)

```bash
# 모든 thesaurus 항목이 인덱스에서 hit하는지 검사
python3 ~/.claude/skills/kist-finder/scripts/self_test.py thesaurus

# 13개 시드 쿼리 평가
python3 ~/.claude/skills/kist-finder/scripts/self_test.py eval
```
