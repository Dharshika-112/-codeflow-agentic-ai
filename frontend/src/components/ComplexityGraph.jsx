import { useEffect, useRef } from 'react';
import * as d3 from 'd3';

export default function ComplexityGraph({ complexity }) {
  const svgRef = useRef(null);

  useEffect(() => {
    if (!complexity || !svgRef.current) return;

    const svg = d3.select(svgRef.current);
    svg.selectAll('*').remove();

    const width = 400, height = 200;
    const margin = { top: 20, right: 20, bottom: 40, left: 40 };

    const data = Array.from({ length: 20 }, (_, i) => ({
      n: i + 1,
      value: complexity.time === 'O(n²)' ? (i + 1) ** 2
           : complexity.time === 'O(n log n)' ? (i + 1) * Math.log2(i + 1)
           : complexity.time === 'O(n)' ? (i + 1)
           : 1
    }));

    const x = d3.scaleLinear().domain([1, 20]).range([margin.left, width - margin.right]);
    const y = d3.scaleLinear().domain([0, d3.max(data, d => d.value)]).range([height - margin.bottom, margin.top]);

    const line = d3.line().x(d => x(d.n)).y(d => y(d.value));

    svg.attr('width', width).attr('height', height);

    svg.append('g').attr('transform', `translate(0,${height - margin.bottom})`).call(d3.axisBottom(x));
    svg.append('g').attr('transform', `translate(${margin.left},0)`).call(d3.axisLeft(y));

    svg.append('path')
      .datum(data)
      .attr('fill', 'none')
      .attr('stroke', '#0e639c')
      .attr('stroke-width', 2)
      .attr('d', line);

    svg.append('text')
      .attr('x', width / 2)
      .attr('y', height - 5)
      .attr('text-anchor', 'middle')
      .attr('fill', '#d4d4d4')
      .attr('font-size', '12px')
      .text(`Complexity: ${complexity.time}`);
  }, [complexity]);

  return (
    <div className="complexity-graph">
      <h3>Complexity Graph</h3>
      <svg ref={svgRef}></svg>
    </div>
  );
}
