def checkInclusion(st1, st2):
    if len(st1) > len(st2):
        return False
    freq_st1 = {}
    k = len(st1)
    for ch in st1:
        if ch in freq_st1:
            freq_st1[ch] += 1
        else:
            freq_st1[ch] = 1

    freq_st2 = {}
    for ch in range(len(st1)):
        if st2[ch] in freq_st2:
            freq_st2[st2[ch]] += 1
        else:
            freq_st2[st2[ch]] = 1

    if freq_st1 == freq_st2:
        return True

    for right in range(len(st1), len(st2)):
        if st2[right] in freq_st2:
            freq_st2[st2[right]] += 1
        else:
            freq_st2[st2[right]] = 1

        leaving = st2[right - k]
        freq_st2[leaving] -= 1

        if freq_st2[leaving] == 0:
            del freq_st2[leaving]
        if freq_st1 == freq_st2:
            return True
    return False


print(checkInclusion("ab", "eidbaooo"))   # True
print(checkInclusion("ab", "eidboaoo"))   # False
print(checkInclusion("abc", "cbadef"))    # True
print(checkInclusion("abcd", "ab"))       # False
print(checkInclusion("ab", "ab"))         # True
print(checkInclusion("aa", "aab"))        # True