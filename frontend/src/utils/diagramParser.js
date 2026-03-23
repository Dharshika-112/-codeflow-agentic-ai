/**
 * Parses diagram JSON from the backend into Mermaid-compatible format.
 */
export function parseDiagram(diagramData) {
  if (!diagramData) return null;

  if (diagramData.type === 'mermaid') {
    return {
      type: 'mermaid',
      content: diagramData.content
    };
  }

  // Convert raw node/edge format to Mermaid
  if (diagramData.nodes && diagramData.edges) {
    return {
      type: 'mermaid',
      content: buildMermaidFromGraph(diagramData.nodes, diagramData.edges)
    };
  }

  return diagramData;
}

function buildMermaidFromGraph(nodes, edges) {
  const lines = ['graph TD'];

  nodes.forEach(node => {
    const shape = getNodeShape(node.type, node.label);
    lines.push(`  ${node.id}${shape}`);
  });

  edges.forEach(edge => {
    const label = edge.label ? `|${edge.label}|` : '';
    lines.push(`  ${edge.from} -->${label} ${edge.to}`);
  });

  return lines.join('\n');
}

function getNodeShape(type, label) {
  switch (type) {
    case 'start':
    case 'end':
      return `([${label}])`;
    case 'decision':
      return `{${label}}`;
    case 'loop':
      return `[/${label}/]`;
    default:
      return `[${label}]`;
  }
}
