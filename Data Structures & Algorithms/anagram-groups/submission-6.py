import array
from collections import defaultdict
import ctypes
import mmap
import random
import struct

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        rng = random.SystemRandom(42)
        LUT_ARR = array.array("Q", (rng.getrandbits(64) for _ in range(256)))
        LUT_ADDR, _ = LUT_ARR.buffer_info()
        ASM_HEX = (
            "4d31c0"  # xor r8, r8
            "4885d2"  # test rdx, rdx
            "741f"  # jz +31 -> ret
            "0fb607"  # movzx eax, byte [rdi]
            "84c0"  # test al, al
            "7406"  # jz +6 -> .end_word
            "4c0304c1"  # add r8, [rcx + rax*8]
            "eb0a"  # jmp +10 -> .next
            "4c8906"  # mov [rsi], r8
            "4883c608"  # add rsi, 8
            "4d31c0"  # xor r8, r8
            "48ffc7"  # inc rdi
            "48ffca"  # dec rdx
            "75df"  # jnz -33 -> .loop
            "c3"  # ret
        )

        MACHINE_CODE = bytes.fromhex(ASM_HEX)
        exec_mem = mmap.mmap(
            -1,
            len(MACHINE_CODE),
            prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC,
        )
        exec_mem.write(MACHINE_CODE)

        func_type = ctypes.CFUNCTYPE(
            None, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p
        )
        batch_hash = func_type(ctypes.addressof(ctypes.c_char.from_buffer(exec_mem)))
        if not strs:
            return []
        n = len(strs)
        raw_buf = ("\x00".join(strs) + "\x00").encode("latin1")
        hashes = array.array("Q", b"\x00" * (n * 8))
        out_addr, _ = hashes.buffer_info()
        batch_hash(raw_buf, hashes.buffer_info()[0], len(raw_buf), LUT_ADDR)
        groups = defaultdict(list)
        for word, h in zip(strs, hashes):
            groups[h].append(word)
        return list(groups.values())
