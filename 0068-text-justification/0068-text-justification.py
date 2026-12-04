class Solution:
    def fullJustify(self, words, maxWidth):
        res = []
        line = []
        line_len = 0

        for w in words:
            # + len(line) = at least 1 space per word already in line
            if line_len + len(w) + len(line) > maxWidth:
                # Justify this line
                if len(line) == 1:
                    res.append(line[0] + ' ' * (maxWidth - len(line[0])))
                else:
                    total_spaces = maxWidth - line_len
                    gaps = len(line) - 1
                    base = total_spaces // gaps
                    extra = total_spaces % gaps

                    justified = ""
                    for i in range(len(line)):
                        justified += line[i]
                        if i < gaps:
                            justified += ' ' * (base + (1 if i < extra else 0))
                    res.append(justified)

                line = []
                line_len = 0

            line.append(w)
            line_len += len(w)

        # Last line - left justified
        last = ' '.join(line)
        last += ' ' * (maxWidth - len(last))
        res.append(last)

        return res