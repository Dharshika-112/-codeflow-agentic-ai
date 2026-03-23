import { useEffect, useRef, useState } from 'react';
import * as d3 from 'd3';

const NODE_W = 180;
const NODE_H = 48;
const H_GAP = 60;
const V_GAP = 90;

export default function FlowDiagram({ diagram }) {
  const svgRef = useRef(null);
  const [activeStep, setActiveStep] = useState(null);

  useEffect(() => {
    if (!diagram || !diagram.nodes || !svgRef.current) return;
    drawGraph(diagram.nodes, diagram.edges, svgRef.current, setActiveStep);
  }, [diagram]);

  const activeNode = diagram?.nodes?.find(n => n.step === activeStep);

  return (
    <div className="flow-diagram">
      <h3>Flow Diagram</h3>
      {activeNode && (
        <div className="node-tooltip" style={{ borderColor: activeNode.color }}>
          <span style={{ color: activeNode.color }}>Step {activeNode.step}</span>
          &nbsp;— {activeNode.label}
          <span className="node-type-badge" style={{ background: activeNode.color }}>
            {activeNode.type}
          </span>
        </div>
      )}
      <div className="svg-scroll">
        <svg ref={svgRef}></svg>
      </div>
      <div className="legend">
        {[
          { type: 'start/end', color: '#4CAF50' },
          { type: 'function', color: '#2196F3' },
          { type: 'loop', color: '#FF9800' },
          { type: 'decision', color: '#00BCD4' },
          { type: 'assignment', color: '#607D8B' },
          { type: 'return', color: '#E91E63' },
          { type: 'class', color: '#9C27B0' },
        ].map(({ type, color }) => (
          <span key={type} className="legend-item">
            <span className="legend-dot" style={{ background: color }}></span>
            {type}
          </span>
        ))}
      </div>
    </div>
  );
}

function drawGraph(nodes, edges, svgEl, setActiveStep) {
  const svg = d3.select(svgEl);
  svg.selectAll('*').remove();

  // Build position map using layered layout
  const positions = layoutNodes(nodes, edges);

  const allX = Object.values(positions).map(p => p.x);
  const allY = Object.values(positions).map(p => p.y);
  const minX = Math.min(...allX);
  const maxX = Math.max(...allX) + NODE_W;
  const maxY = Math.max(...allY) + NODE_H;

  const width = Math.max(maxX - minX + 80, 600);
  const height = maxY + 80;

  svg.attr('width', width).attr('height', height);

  const g = svg.append('g').attr('transform', 'translate(40, 40)');

  // Arrow marker
  svg.append('defs').append('marker')
    .attr('id', 'arrow')
    .attr('viewBox', '0 -5 10 10')
    .attr('refX', 10)
    .attr('refY', 0)
    .attr('markerWidth', 6)
    .attr('markerHeight', 6)
    .attr('orient', 'auto')
    .append('path')
    .attr('d', 'M0,-5L10,0L0,5')
    .attr('fill', '#aaa');

  // Draw edges
  edges.forEach(edge => {
    const src = positions[edge.from];
    const dst = positions[edge.to];
    if (!src || !dst) return;

    const x1 = src.x - minX + NODE_W / 2;
    const y1 = src.y + NODE_H;
    const x2 = dst.x - minX + NODE_W / 2;
    const y2 = dst.y;

    // Curved path for back-edges (loops)
    const isBackEdge = y2 <= y1;
    let pathD;
    if (isBackEdge) {
      const cx = x1 + 100;
      pathD = `M${x1},${y1} C${cx},${y1 + 30} ${cx},${y2 - 30} ${x2},${y2}`;
    } else {
      const midY = (y1 + y2) / 2;
      pathD = `M${x1},${y1} C${x1},${midY} ${x2},${midY} ${x2},${y2}`;
    }

    g.append('path')
      .attr('d', pathD)
      .attr('fill', 'none')
      .attr('stroke', isBackEdge ? '#FF9800' : '#555')
      .attr('stroke-width', 1.5)
      .attr('stroke-dasharray', isBackEdge ? '5,3' : null)
      .attr('marker-end', 'url(#arrow)');

    if (edge.label) {
      const midX = (x1 + x2) / 2;
      const midY = (y1 + y2) / 2;
      g.append('text')
        .attr('x', midX + 6)
        .attr('y', midY)
        .attr('fill', '#aaa')
        .attr('font-size', '10px')
        .text(edge.label);
    }
  });

  // Draw nodes
  nodes.forEach((node, i) => {
    const pos = positions[node.id];
    if (!pos) return;

    const x = pos.x - minX;
    const y = pos.y;
    const isRound = node.type === 'start' || node.type === 'end';
    const isDiamond = node.type === 'decision';

    const nodeG = g.append('g')
      .attr('transform', `translate(${x}, ${y})`)
      .style('cursor', 'pointer')
      .on('mouseenter', () => setActiveStep(node.step))
      .on('mouseleave', () => setActiveStep(null));

    // Animate in
    nodeG.style('opacity', 0)
      .transition()
      .delay(i * 60)
      .duration(300)
      .style('opacity', 1);

    if (isDiamond) {
      const cx = NODE_W / 2, cy = NODE_H / 2;
      const hw = NODE_W / 2, hh = NODE_H / 2 + 6;
      nodeG.append('polygon')
        .attr('points', `${cx},${cy - hh} ${cx + hw},${cy} ${cx},${cy + hh} ${cx - hw},${cy}`)
        .attr('fill', node.color)
        .attr('stroke', '#fff')
        .attr('stroke-width', 2)
        .attr('rx', 4);
    } else if (isRound) {
      nodeG.append('rect')
        .attr('width', NODE_W)
        .attr('height', NODE_H)
        .attr('rx', NODE_H / 2)
        .attr('fill', node.color)
        .attr('stroke', '#fff')
        .attr('stroke-width', 2);
    } else {
      nodeG.append('rect')
        .attr('width', NODE_W)
        .attr('height', NODE_H)
        .attr('rx', 8)
        .attr('fill', node.color)
        .attr('stroke', '#fff')
        .attr('stroke-width', 1.5);
    }

    // Step badge
    nodeG.append('circle')
      .attr('cx', 14)
      .attr('cy', 14)
      .attr('r', 10)
      .attr('fill', 'rgba(0,0,0,0.3)');

    nodeG.append('text')
      .attr('x', 14)
      .attr('y', 18)
      .attr('text-anchor', 'middle')
      .attr('fill', '#fff')
      .attr('font-size', '9px')
      .attr('font-weight', 'bold')
      .text(node.step);

    // Label
    nodeG.append('text')
      .attr('x', NODE_W / 2)
      .attr('y', NODE_H / 2 + 5)
      .attr('text-anchor', 'middle')
      .attr('fill', '#fff')
      .attr('font-size', '11px')
      .attr('font-weight', '500')
      .text(truncate(node.label, 22));
  });
}

function layoutNodes(nodes, edges) {
  // Assign layers (topological sort)
  const inDegree = {};
  const adjList = {};
  nodes.forEach(n => { inDegree[n.id] = 0; adjList[n.id] = []; });
  edges.forEach(e => {
    if (adjList[e.from] !== undefined) adjList[e.from].push(e.to);
    if (inDegree[e.to] !== undefined) inDegree[e.to]++;
  });

  const layers = {};
  const queue = nodes.filter(n => inDegree[n.id] === 0).map(n => n.id);
  queue.forEach(id => { layers[id] = 0; });

  const visited = new Set(queue);
  let qi = 0;
  while (qi < queue.length) {
    const cur = queue[qi++];
    (adjList[cur] || []).forEach(next => {
      const newLayer = (layers[cur] || 0) + 1;
      if (!visited.has(next) || (layers[next] || 0) < newLayer) {
        layers[next] = newLayer;
        if (!visited.has(next)) {
          visited.add(next);
          queue.push(next);
        }
      }
    });
  }

  // Group by layer
  const byLayer = {};
  nodes.forEach(n => {
    const layer = layers[n.id] || 0;
    if (!byLayer[layer]) byLayer[layer] = [];
    byLayer[layer].push(n.id);
  });

  const positions = {};
  Object.entries(byLayer).forEach(([layer, ids]) => {
    const y = parseInt(layer) * (NODE_H + V_GAP);
    const totalW = ids.length * (NODE_W + H_GAP) - H_GAP;
    ids.forEach((id, i) => {
      positions[id] = {
        x: i * (NODE_W + H_GAP) - totalW / 2 + 300,
        y
      };
    });
  });

  return positions;
}

function truncate(str, max) {
  return str.length > max ? str.slice(0, max) + '…' : str;
}
