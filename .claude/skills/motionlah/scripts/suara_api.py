#!/usr/bin/env python3
"""MotionLah — suara, kesan bunyi dan muzik latar ElevenLabs melalui API key (laluan B).

Tanpa pip: cukup Python 3.8+. Kunci dibaca daripada fail .env (ELEVENLABS_API_KEY=...) di folder
semasa atau mana-mana folder induknya, atau daripada env ELEVENLABS_API_KEY. Kunci TIDAK PERNAH
dicetak; simpan sekali dengan arahan `kunci` dalam Terminal, jangan tampal dalam sembang.

Pemakaian (jalankan dari folder projek):
  python3 suara_api.py kunci                                  # simpan kunci ke ./.env (input tersembunyi)
  python3 suara_api.py semak                                  # sahkan kunci + baki kredit
  python3 suara_api.py senarai-suara --cari malay             # suara dalam akaun: nama · id · bahasa
  python3 suara_api.py vo --skrip vo-script.md --kering       # anggaran aksara/saat, tanpa API
  python3 suara_api.py vo --skrip vo-script.md --babak 1      # assets/audio/vo1.mp3 (ujian suara)
  python3 suara_api.py vo --skrip vo-script.md --semua        # vo1.mp3 … voN.mp3
  python3 suara_api.py vo --teks "Ayat." --suara <id> -o assets/audio/vo1.mp3
  python3 suara_api.py sfx "soft cartoon pop, short" --saat 0.5 -o assets/audio/sfx-pop.mp3
  python3 suara_api.py muzik "calm acoustic guitar, warm" --saat 60 -o assets/audio/music.mp3
  python3 suara_api.py muzik --rencana rencana.json -o assets/audio/music.mp3
  python3 suara_api.py transkrip assets/audio/vo1.mp3        # semak sebutan (speech-to-text)
"""
import argparse, getpass, json, os, pathlib, re, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, uuid

ASAS = 'https://api.elevenlabs.io'
FORMAT = 'mp3_44100_128'
NAMA_KUNCI = 'ELEVENLABS_API_KEY'
KADAR = 14.9  # aksara sesaat: eleven_v4, suara Melayu Malaysia, speed 1,0
SKRIP = os.path.abspath(__file__)
BARIS_KUNCI = re.compile(r'\s*(export\s+)?ELEVENLABS_API_KEY\s*=')


def asas_url():
    # Penggantian hanya untuk ujian setempat atau hos rasmi ElevenLabs: kunci tidak boleh dihantar ke tempat lain.
    u = os.environ.get('ELEVENLABS_BASE_URL', '').rstrip('/')
    if not u:
        return ASAS
    p = urllib.parse.urlparse(u)
    hos = p.hostname or ''
    if (p.scheme in ('http', 'https') and hos in ('127.0.0.1', 'localhost', '::1')) or \
            (p.scheme == 'https' and (hos == 'elevenlabs.io' or hos.endswith('.elevenlabs.io'))):
        return u
    sys.exit('ELEVENLABS_BASE_URL ditolak: hanya localhost atau https://*.elevenlabs.io dibenarkan.')


def baca_env(fail):
    for b in fail.read_text(encoding='utf-8', errors='replace').splitlines():
        if BARIS_KUNCI.match(b):
            return b.split('=', 1)[1].strip().strip('"').strip("'")
    return ''


def kunci_api(folder):
    asas_url()  # tolak hos asing SEBELUM kunci dibaca
    k = os.environ.get(NAMA_KUNCI, '').strip()
    if not k:
        d = pathlib.Path(folder).resolve()
        for f in [d, *d.parents]:
            if (f / '.env').is_file():
                k = baca_env(f / '.env')
                if k:
                    break
    if not k:
        sys.exit('Kunci API ElevenLabs belum disimpan.\n'
                 f'Jalankan dalam Terminal (bukan dalam sembang): python3 "{SKRIP}" kunci\n'
                 'Tampal kunci bila diminta; ia tidak kelihatan dan terus disimpan dalam .env. '
                 'Jangan tampal kunci dalam sembang.')
    return k


def bersih(teks, kunci):
    return teks.replace(kunci, '•••') if kunci else teks


def mesej_ralat(kod, isi):
    try:
        d = json.loads(isi).get('detail', isi)
        msg = d.get('message') or d.get('status') or json.dumps(d) if isinstance(d, dict) else str(d)
    except (ValueError, AttributeError):
        msg = isi
    msg = msg.strip()[:240]
    if kod == 401:
        return (f'Kunci ditolak (401): {msg}\nSemak kunci (jalankan "kunci" semula), atau kalau kunci dihadkan '
                '(Restrict Key), benarkan akses kepada ciri ini di ElevenLabs → Developers → API Keys.')
    if kod == 402:
        return f'Kredit ElevenLabs tidak mencukupi (402): {msg}'
    if kod == 403:
        return f'Akses ditolak (403): {msg}\nCiri ini mungkin tiada dalam pelan anda, atau kunci tiada kebenaran untuknya.'
    return f'ElevenLabs membalas {kod}: {msg}'


def panggil(kaedah, jalur, kunci, badan=None, jenis='application/json', cuba=3):
    data = None
    kepala = {'xi-api-key': kunci}
    if badan is not None:
        data = badan if isinstance(badan, bytes) else json.dumps(badan).encode('utf-8')
        kepala['Content-Type'] = jenis
    for i in range(1, cuba + 1):
        req = urllib.request.Request(asas_url() + jalur, data=data, headers=kepala, method=kaedah)
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            isi = e.read().decode('utf-8', 'replace')
            # 4xx selain 429 tidak akan pulih kalau diulang.
            if i < cuba and (e.code == 429 or e.code >= 500):
                time.sleep(2.5 * i)
                continue
            sys.exit(bersih(mesej_ralat(e.code, isi), kunci))
        except urllib.error.URLError as e:
            if i < cuba:
                time.sleep(2.5 * i)
                continue
            sys.exit(bersih(f'Tidak dapat menghubungi ElevenLabs: {e.reason}', kunci))


def durasi(fail):
    fp = shutil.which('ffprobe')
    if not fp:
        return None
    try:
        out = subprocess.run([fp, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(fail)],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        return float(out)
    except (ValueError, OSError, subprocess.SubprocessError):
        return None


def saat(n):
    return f'{n:.1f}'.replace('.', ',') + ' saat'


def simpan(buf, keluar, nota=''):
    p = pathlib.Path(keluar)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(buf)
    d = durasi(p)
    print(f'{p} · {saat(d) if d is not None else f"{len(buf) // 1024} KB"}{" · " + nota if nota else ""}')


def ayat(teks):
    return [s for s in re.split(r'(?<=[.!?…])\s+', teks.strip()) if s]


def baca_skrip(fail):
    teks = pathlib.Path(fail).read_text(encoding='utf-8')
    babak, suara = [], None
    for b in teks.splitlines():
        m = re.match(r'\s*\|\s*(\d+)\s*\|(.*)\|\s*$', b)
        if m:
            babak.append((int(m.group(1)), m.group(2).split('|')[-1].strip()))
        elif suara is None and b.lower().startswith('suara:'):
            m = re.search(r'\b([A-Za-z0-9]{20})\b', b)
            suara = m.group(1) if m else None
    return babak, suara


def pilih(spec, ada):
    mahu = set()
    for bhg in spec.split(','):
        a, _, b = bhg.strip().partition('-')
        mahu.update(range(int(a), int(b or a) + 1))
    hilang = sorted(mahu - set(ada))
    if hilang:
        sys.exit(f'Babak {hilang} tiada dalam skrip.')
    return mahu


def cmd_kunci(a):
    fail = pathlib.Path(a.folder).resolve() / '.env'
    tanya = 'Tampal API key ElevenLabs (tidak kelihatan semasa ditampal), kemudian tekan Enter: '
    try:
        k = getpass.getpass(tanya) if sys.stdin.isatty() else sys.stdin.readline()
    except (EOFError, KeyboardInterrupt):
        sys.exit('\nDibatalkan. Tiada apa-apa disimpan.')
    k = k.strip()
    if not k:
        sys.exit('Tiada kunci ditampal. Tiada apa-apa disimpan.')
    if re.search(r'\s', k):
        sys.exit('Kunci mengandungi ruang kosong. Salin semula dari ElevenLabs. Tiada apa-apa disimpan.')
    baris = fail.read_text(encoding='utf-8').splitlines() if fail.exists() else []
    baru = f'{NAMA_KUNCI}={k}'
    i = next((n for n, b in enumerate(baris) if BARIS_KUNCI.match(b)), None)
    if i is None:
        baris.append(baru)
    else:
        baris[i] = baru
    fd = os.open(fail, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as h:
        h.write('\n'.join(baris) + '\n')
    try:
        os.chmod(fail, 0o600)
    except OSError:
        pass
    print(f'Disimpan dalam {fail} (kunci tidak dipaparkan).\nSahkan: python3 "{SKRIP}" semak')


def cmd_semak(a):
    k = kunci_api(a.folder)
    s = json.loads(panggil('GET', '/v1/user/subscription', k))
    had, guna = s.get('character_limit', 0), s.get('character_count', 0)
    print(f'Kunci sah. Baki kredit: {had - guna:,} daripada {had:,} (pelan {s.get("tier", "?")}).')


def cmd_senarai(a):
    k = kunci_api(a.folder)
    q = '/v2/voices?page_size=100' + (f'&search={urllib.parse.quote(a.cari)}' if a.cari else '')
    suara = json.loads(panggil('GET', q, k)).get('voices', [])
    if not suara:
        print('Tiada suara dijumpai. Tambah suara Melayu dari Voices → Explore di laman ElevenLabs, kemudian cuba lagi.')
    for v in suara:
        lb = v.get('labels') or {}
        bahasa = ', '.join(x for x in (lb.get('language'), lb.get('accent')) if x)
        print(f'{v.get("name")} · {v.get("voice_id")} · {bahasa or "-"} · {v.get("category", "")}')


def cmd_vo(a):
    if a.skrip:
        babak, suara_kepala = baca_skrip(a.skrip)
        if not babak:
            sys.exit(f'Tiada baris "| # | Babak | Skrip |" dalam {a.skrip}.')
        projek = pathlib.Path(a.skrip).resolve().parent
        if a.kering:
            mahu = pilih(a.babak, [n for n, _ in babak]) if a.babak else {n for n, _ in babak}
        elif a.semua:
            mahu = {n for n, _ in babak}
        elif a.babak:
            mahu = pilih(a.babak, [n for n, _ in babak])
        else:
            sys.exit('Pilih babak: --babak 1 (uji suara babak 1 dahulu), --babak 2-5, atau --semua.')
        kerja = []
        for i, (n, teks) in enumerate(babak):
            if n not in mahu:
                continue
            seb = ayat(babak[i - 1][1])[-1] if i > 0 else None
            sel = ayat(babak[i + 1][1])[0] if i + 1 < len(babak) else None
            kerja.append((teks, projek / 'assets' / 'audio' / f'vo{n}.mp3', seb, sel))
        suara = a.suara or suara_kepala
    else:
        if not a.teks or not a.o:
            sys.exit('Guna --skrip vo-script.md, atau --teks "…" bersama -o fail.mp3.')
        kerja = [(a.teks, pathlib.Path(a.o), a.sebelum, a.selepas)]
        suara = a.suara
    if a.kering:
        jumlah = 0
        for teks, keluar, _, _ in kerja:
            jumlah += len(teks)
            print(f'{keluar.name} · {len(teks)} aksara · ±{saat(len(teks) / KADAR)}')
        print(f'Jumlah: {jumlah} aksara ≈ {jumlah} kredit VO, ±{saat(jumlah / KADAR)} suara '
              f'(anggaran {str(KADAR).replace(".", ",")} aksara sesaat).')
        return
    if not suara:
        sys.exit('Id suara tiada: tulis dalam kepala vo-script.md ("Suara: Nama (id)") atau guna --suara <id>.')
    k = kunci_api(a.folder)
    for teks, keluar, seb, sel in kerja:
        badan = {'text': teks, 'model_id': a.model,
                 'voice_settings': {'stability': a.stability, 'similarity_boost': a.similarity, 'speed': a.speed}}
        if a.bahasa != 'tiada':
            badan['language_code'] = a.bahasa
        if a.seed is not None:
            badan['seed'] = a.seed
        # Satu ayat jiran sahaja: konteks satu perenggan penuh memanjangkan durasi ±25%.
        if seb:
            badan['previous_text'] = seb
        if sel:
            badan['next_text'] = sel
        buf = panggil('POST', f'/v1/text-to-speech/{suara}?output_format={FORMAT}', k, badan)
        simpan(buf, keluar, f'{len(teks)} aksara')


def cmd_sfx(a):
    k = kunci_api(a.folder)
    badan = {'text': a.prompt, 'model_id': 'eleven_text_to_sound_v2', 'prompt_influence': a.pengaruh}
    if a.saat:
        badan['duration_seconds'] = min(30.0, max(0.5, a.saat))  # API menolak di luar julat ini
    simpan(panggil('POST', f'/v1/sound-generation?output_format={FORMAT}', k, badan), a.o)


def cmd_muzik(a):
    if a.rencana:
        bhg = json.loads(pathlib.Path(a.rencana).read_text(encoding='utf-8'))
        model = a.model or 'music_v2'
        if model == 'music_v1':
            sys.exit('--rencana perlukan music_v2 (atau lebih baharu). Untuk music_v1 guna prompt.')
        if not 1 <= len(bhg) <= 30 or any(not 3 <= b['saat'] <= 120 for b in bhg) or not 3 <= sum(b['saat'] for b in bhg) <= 600:
            sys.exit('Rencana muzik: 1–30 bahagian, setiap bahagian 3–120 saat, jumlah 3–600 saat.')
        # force_instrumental ditolak bersama composition_plan; instrumental datang daripada 'vocals' yang dihindari.
        badan = {'model_id': model, 'composition_plan': {'chunks': [
            {'text': b.get('teks', ''), 'duration_ms': round(b['saat'] * 1000),
             'positive_styles': b.get('gaya', []),
             'negative_styles': b.get('hindari', []) + ([] if 'vocals' in b.get('hindari', []) else ['vocals'])}
            for b in bhg]}}
    else:
        if not a.prompt:
            sys.exit('Beri prompt muzik dalam bahasa Inggeris, atau --rencana rencana.json.')
        badan = {'model_id': a.model or 'music_v1', 'prompt': a.prompt, 'force_instrumental': True}
        if a.saat:
            if not 3 <= a.saat <= 600:
                sys.exit('Panjang muzik mesti 3–600 saat.')
            badan['music_length_ms'] = round(a.saat * 1000)
    k = kunci_api(a.folder)
    simpan(panggil('POST', f'/v1/music?output_format={FORMAT}', k, badan), a.o)


def cmd_transkrip(a):
    k = kunci_api(a.folder)
    sempadan = uuid.uuid4().hex
    bhg = [f'--{sempadan}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\n{a.model}\r\n'.encode()]
    if a.bahasa != 'tiada':
        bhg.append(f'--{sempadan}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\n{a.bahasa}\r\n'.encode())
    bhg.append(f'--{sempadan}\r\nContent-Disposition: form-data; name="file"; filename="audio.mp3"\r\n'
               'Content-Type: audio/mpeg\r\n\r\n'.encode() + pathlib.Path(a.fail).read_bytes() + b'\r\n')
    bhg.append(f'--{sempadan}--\r\n'.encode())
    hasil = panggil('POST', '/v1/speech-to-text', k, b''.join(bhg), f'multipart/form-data; boundary={sempadan}')
    print(json.loads(hasil).get('text', ''))


def main():
    ap = argparse.ArgumentParser(description='Suara, kesan bunyi dan muzik ElevenLabs melalui API key (MotionLah).')
    ap.add_argument('--folder', default='.', help='folder permulaan carian .env (lalai: folder semasa)')
    sub = ap.add_subparsers(dest='arahan', required=True)

    sub.add_parser('kunci', help='simpan API key ke .env dengan input tersembunyi').set_defaults(f=cmd_kunci)
    sub.add_parser('semak', help='sahkan kunci dan papar baki kredit').set_defaults(f=cmd_semak)
    s = sub.add_parser('senarai-suara', help='senarai suara dalam akaun')
    s.add_argument('--cari', default='')
    s.set_defaults(f=cmd_senarai)

    s = sub.add_parser('vo', help='voiceover (model eleven_v4, bahasa ms)')
    s.add_argument('--skrip', help='vo-script.md: setiap baris jadual = assets/audio/voN.mp3')
    s.add_argument('--babak', help='cth. 1 atau 2-5 atau 1,3')
    s.add_argument('--semua', action='store_true')
    s.add_argument('--kering', action='store_true', help='anggaran aksara dan saat sahaja, tanpa API')
    s.add_argument('--teks')
    s.add_argument('-o')
    s.add_argument('--sebelum', help='satu ayat sebelum (konteks intonasi)')
    s.add_argument('--selepas', help='satu ayat selepas (konteks intonasi)')
    s.add_argument('--suara', help='id suara (lalai: dari kepala vo-script.md)')
    s.add_argument('--model', default='eleven_v4')
    s.add_argument('--bahasa', default='ms', help='kod bahasa, atau "tiada" supaya model meneka sendiri')
    s.add_argument('--speed', type=float, default=1.0)
    s.add_argument('--stability', type=float, default=0.40)
    s.add_argument('--similarity', type=float, default=0.80)
    s.add_argument('--seed', type=int)
    s.set_defaults(f=cmd_vo)

    s = sub.add_parser('sfx', help='kesan bunyi (eleven_text_to_sound_v2)')
    s.add_argument('prompt', help='bahasa Inggeris, pendek dan spesifik')
    s.add_argument('-o', required=True)
    s.add_argument('--saat', type=float, help='0,5–30 saat (lalai: model memilih)')
    s.add_argument('--pengaruh', type=float, default=0.72, help='prompt_influence 0–1')
    s.set_defaults(f=cmd_sfx)

    s = sub.add_parser('muzik', help='muzik latar instrumental (music_v1 prompt / music_v2 rencana)')
    s.add_argument('prompt', nargs='?')
    s.add_argument('-o', required=True)
    s.add_argument('--saat', type=float, help='panjang 3–600 saat (prompt sahaja)')
    s.add_argument('--rencana', help='JSON: [{"saat", "teks", "gaya": [], "hindari": []}, …]')
    s.add_argument('--model')
    s.set_defaults(f=cmd_muzik)

    s = sub.add_parser('transkrip', help='speech-to-text untuk semak sebutan VO')
    s.add_argument('fail')
    s.add_argument('--bahasa', default='ms')
    s.add_argument('--model', default='scribe_v1')
    s.set_defaults(f=cmd_transkrip)

    a = ap.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
