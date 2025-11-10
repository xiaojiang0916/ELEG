from graphviz import Digraph

def plot_unet_u(in_channels=3, base=64, depth=4):
    g = Digraph('UNet_U', format='svg')
    # TB 表示自上而下的布局，便于形成左编码/右解码的 U 形
    g.attr(rankdir='TB', fontsize='12')
    g.node('I', f'Input: 256x256x{in_channels}')

    # 编码路径（左列，向下）
    enc = []
    prev = 'I'
    ch = base
    for i in range(1, depth+1):
        en = f'E{i}'
        g.node(en, f'Conv 3x3\n{ch}')
        g.edge(prev, en)
        enc.append(en)
        prev = en
        ch *= 2  # 通道数翻倍

    # 瓶颈
    B = 'B'
    g.node(B, f'Bottleneck\nConv 3x3\n{ch}')
    g.edge(prev, B)

    # 解码路径（右列，向上）
    dec_prev = B
    for i in range(depth, 0, -1):
        dn = f'D{i}'
        g.node(dn, f'Dec 3x3\n{base*(2**(i-1))}')
        g.edge(dec_prev, dn)
        dec_prev = dn

    # 输出
    O = 'O'
    g.node(O, 'Output: 1x1 Conv')
    g.edge(dec_prev, O)

    # 跳跃连接（左列 E1..E4 到 右列 D1..D4，虚线）
    for i in range(depth):
        g.edge(enc[i], f'D{i+1}', style='dashed')

    # 生成图片
    g.render('unet_u', view=False)

if __name__ == '__main__':
    plot_unet_u()
