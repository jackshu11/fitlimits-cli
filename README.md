# fitlimits-cli

Calculate worst-case hole and shaft limits and signed diametral clearance from drawing deviations. Runs offline with Python 3.10+ and the standard library.

按图纸给定的上下偏差计算孔轴极限尺寸及直径间隙。单位统一为 mm，偏差按下偏差、上偏差的顺序填写。

~~~sh
python fitlimits.py 20 --hole 0 0.021 --shaft -0.020 -0.007
~~~

| Result / 结果 | Min (mm) | Max (mm) |
|---|---:|---:|
| Hole / 孔 | 20 | 20.021 |
| Shaft / 轴 | 19.980 | 19.993 |
| Clearance / 直径间隙 | 0.007 | 0.041 |

Minimum clearance = smallest hole − largest shaft. Maximum clearance = largest hole − smallest shaft. Negative values indicate interference. A range crossing zero gives a transition fit. A single zero gives line-to-line contact.

负值表示过盈，跨零表示过渡配合。此例为间隙配合。输入为偏差值，不能直接输入 H7 等代号。仅计算尺寸极限，未考虑形位误差和温度影响。

Use up to six decimal places. Append `--json` for decimal strings in [min, max] order. No tolerance tables, thermal or geometric corrections are applied.

## Development

Run `python -m unittest -v` from this directory. For a discrepancy, include a reproducible command and the expected limits using non-confidential sample dimensions.

MIT licensed.
