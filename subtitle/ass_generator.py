import textwrap

def format_time(t):
    total_cs = int(round(t * 100))
    cs = total_cs % 100
    total_s = total_cs // 100
    s = total_s % 60
    m = (total_s // 60) % 60
    h = total_s // 3600
    return f"{h}:{m:02}:{s:02}.{cs:02}"

def smart_wrap(text, max_chars):
    words = text.split()
    lines = []
    current = ""
    for w in words:
        if len(current) + len(w) + 1 <= max_chars:
            current += (" " if current else "") + w
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)
    # Giới hạn số dòng tối đa trả về để tránh đè lên nhau
    return lines

def create_ass(words, output_path, max_chars_per_line, max_lines):

    HEADER = """[Script Info]
    ScriptType: v4.00+
    PlayResX:1920
    PlayResY:1080

    [V4+ Styles]
    Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
    Style: Top,Arial,80,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,0,8,80,80,80,1
    Style: Middle,Arial,80,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,0,5,80,80,80,1
    Style: Bottom,Arial,80,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,0,2,80,80,80,1

    [Events]
    Format: Layer,Start,End,Style,MarginL,MarginR,MarginV,Effect,Text
    """

    events = []
    blocks = []
    current = []

    # ==========================
    # Split words -> blocks
    # ==========================

    for w in words:

        test = current + [w]
        text = " ".join(x["word"] for x in test)
        wrapped = textwrap.wrap(text, width=max_chars_per_line)

        if len(wrapped) > max_lines and current:
            blocks.append(current)
            current = [w]
        else:
            current = test

    if current:
        blocks.append(current)

    video_end = words[-1]["end"]
    total = len(blocks)

    # ==========================
    # Generate ASS events
    # ==========================

    for i, block in enumerate(blocks):

        start_time = block[0]["start"]
        slot = i % 3

        if slot == 0:
            style = "Top"
        elif slot == 1:
            style = "Middle"
        else:
            style = "Bottom"

        # ===== timing =====

        if i + 3 < total:
            end_time = blocks[i + 3 - (i % 3)][0]["start"] - 0.05
        elif i < total // 3 * 3 and total % 3 != 0:
            end_time = blocks[i + (total // 3 * 3) - i][0]["start"] - 0.05
        else:
            end_time = max(block[-1]["end"], video_end)

        start = format_time(start_time)
        end = format_time(end_time)

        text = " ".join(w["word"] for w in block)
        lines = smart_wrap(text, max_chars_per_line)
        txt = "\\N".join(lines)

        events.append(
            f"Dialogue:0,{start},{end},{style},0,0,0,,{txt}"
        )

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(HEADER)
        f.write("\n".join(events))