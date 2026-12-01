from collections import defaultdict
import ctypes
import mmap
import random

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        rng = random.SystemRandom(42)
        LUT = (ctypes.c_uint64 * 256)(*(rng.getrandbits(64) for _ in range(256)))
        ASM_HEX = (
    "4d31c0"  # 00: xor r8, r8
    "4885d2"  # 03: test rdx, rdx
    "741f"  # 06: jz +31 -> 0x27 (ret)
    "0fb607"  # 08: movzx eax, byte [rdi] (.loop)
    "84c0"  # 0b: test al, al
    "7406"  # 0d: jz +6 -> 0x15 (.end_word)
    "4c0304c1"  # 0f: add r8, [rcx + rax*8]
    "eb0a"  # 13: jmp +10 -> 0x1f (.next)
    "4c8906"  # 15: mov [rsi], r8 (.end_word)
    "4883c608"  # 18: add rsi, 8
    "4d31c0"  # 1c: xor r8, r8
    "48ffc7"  # 1f: inc rdi (.next)
    "48ffca"  # 22: dec rdx
    "75df"  # 25: jnz -33 -> 0x08 (.loop)
    "c3"  # 27: ret
)

                
        MACHINE_CODE = bytes.fromhex(ASM_HEX)

        exec_mem = mmap.mmap(
            -1,
            len(MACHINE_CODE),
            prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC,
        )
        exec_mem.write(MACHINE_CODE)

        func_type = ctypes.CFUNCTYPE(
            None,
            ctypes.c_char_p,
            ctypes.POINTER(ctypes.c_uint64),
            ctypes.c_size_t,
            ctypes.POINTER(ctypes.c_uint64),
        )
        batch_hash = func_type(ctypes.addressof(ctypes.c_char.from_buffer(exec_mem)))
        if not strs:
            return []
        raw_buf = ("\x00".join(strs) + "\x00").encode("utf-8")
        n = len(strs)
        hashes = (ctypes.c_uint64 * n)()

        batch_hash(raw_buf, hashes, len(raw_buf), LUT)

        groups = defaultdict(list)
        for word, h in zip(strs, hashes):
            groups[h].append(word)

        return list(groups.values())
