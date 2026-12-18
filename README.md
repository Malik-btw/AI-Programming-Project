<p align="center">
  <img src="assets/banner.svg" alt="AI Programming Coursework banner" width="864" />
</p>

<p align="center">
  Coursework repository for AI Programming. <strong>Project 1</strong> is complete: a zero-dependency Python 3 implementation of <strong>Uniform-Cost Search</strong> (<code>proj1/find_route.py</code>) with a custom Southern California graph and 10 verified test cases. Project 2 and Project 3 contain untouched course starter files.
</p>

## Uniform-Cost Search Walkthrough

<p align="center">
  <img src="assets/ucs-demo.svg" alt="Animated walkthrough of Uniform-Cost Search on proj1/custom_map.txt from Riverside to Irvine (52 km)" width="864" />
</p>

Step-by-step min-heap (`heapq`) expansion on Malik's [`proj1/custom_map.txt`](proj1/custom_map.txt) from `Riverside` to `Irvine`, finding the optimal `52 km` path while avoiding the longer `68 km` detour through `Ontario` and leaving the disconnected `SanDiego`/`ChulaVista` component unreachable.

## Quick Start

Requires Python 3 (standard library only: `heapq`, `sys`, `itertools`).

```bash
cd proj1 && python3 find_route.py input1.txt Bremen Frankfurt
```

```text
distance: 455 km
route:
Bremen to Dortmund, 234 km
Dortmund to Frankfurt, 221 km
```

<details>
<summary><strong>More Verified Example Outputs</strong></summary>
<p>Unreachable pair (<code>input1.txt</code>):</p>
<pre><code>cd proj1 &amp;&amp; python3 find_route.py input1.txt Frankfurt London
distance: infinity
route:
none</code></pre>
<p>Same origin and destination (<code>input1.txt</code>):</p>
<pre><code>cd proj1 &amp;&amp; python3 find_route.py input1.txt Bremen Bremen
distance: 0 km
route:
Bremen to Bremen, 0 km</code></pre>
<p>Custom Southern California map, optimal route (<code>custom_map.txt</code>):</p>
<pre><code>cd proj1 &amp;&amp; python3 find_route.py custom_map.txt Riverside Irvine
distance: 52 km
route:
Riverside to Corona, 15 km
Corona to Anaheim, 25 km
Anaheim to Irvine, 12 km</code></pre>
<p>Custom map, disconnected island (<code>custom_map.txt</code>):</p>
<pre><code>cd proj1 &amp;&amp; python3 find_route.py custom_map.txt Riverside SanDiego
distance: infinity
route:
none</code></pre>
<p>See <a href="proj1/test_cases.txt"><code>proj1/test_cases.txt</code></a> for all 10 verified test cases covering both <code>input1.txt</code> and <code>custom_map.txt</code>.</p>
</details>

<details>
<summary><strong>How <code>find_route.py</code> Works</strong></summary>
<ul>
<li><strong><code>load_map(filename)</code></strong>: Reads lines until <code>END OF INPUT</code>, skips blank lines, parses <code>city1 city2 distance</code> triples, and builds an undirected weighted adjacency list dictionary.</li>
<li><strong><code>uniform_cost_search(graph, origin, destination)</code></strong>: Returns <code>(0, [(origin, destination, 0)])</code> immediately when <code>origin == destination</code>. Otherwise pushes tuples of <code>(total_distance, tie_breaker, current_city, cities_in_route, route_steps)</code> onto a <code>heapq</code> min-heap using <code>itertools.count()</code> as a tie-breaker so Python never compares city names or route lists. Popping <code>destination</code> returns the optimal total distance and step list; exhausting the heap returns <code>None</code>.</li>
<li><strong><code>print_result(result)</code></strong>: Prints <code>distance: infinity</code> and <code>none</code> when unreachable, or the total distance and each road segment formatted as <code>city1 to city2, distance km</code>.</li>
<li><strong><code>main()</code></strong>: Validates the 3-argument CLI (<code>input_filename origin_city destination_city</code>) and coordinates loading, search, and output.</li>
</ul>
<p><strong>Design note:</strong> Cycle prevention uses a per-route check (<code>if neighbor in cities_in_route</code>) rather than a global closed set. That keeps the implementation concise and optimal on small classroom maps, though a global closed set or best-cost table would avoid re-expanding nodes on larger cyclic graphs.</p>
</details>

<details>
<summary><strong>Repository Layout</strong></summary>
<table>
<thead>
<tr><th>Path</th><th>Status</th><th>Contents</th></tr>
</thead>
<tbody>
<tr><td><code>proj1/find_route.py</code></td><td><strong>Completed (Malik)</strong></td><td>Uniform-Cost Search CLI (<code>heapq</code> + <code>itertools.count()</code>)</td></tr>
<tr><td><code>proj1/custom_map.txt</code></td><td><strong>Completed (Malik)</strong></td><td>Southern California test graph with a disconnected <code>SanDiego</code>/<code>ChulaVista</code> island</td></tr>
<tr><td><code>proj1/test_cases.txt</code></td><td><strong>Completed (Malik)</strong></td><td>10 verified CLI test cases for <code>input1.txt</code> and <code>custom_map.txt</code></td></tr>
<tr><td><code>proj1/input1.txt</code>, <code>input2.txt</code>, <code>assignment1_pic1.png</code></td><td>Course starter</td><td>Untouched provided map files and reference diagram</td></tr>
<tr><td><code>proj2/</code></td><td>Course starter</td><td>Untouched MaxConnect-4 starter files (Python, Java, C++, PDF, inputs)</td></tr>
<tr><td><code>proj3/</code></td><td>Course starter</td><td>Untouched Wumpus/propositional logic starter files (Python, Java, C++, KB samples, <code>test-cases/</code>)</td></tr>
<tr><td><code>src/main.py</code>, <code>tests/test_main.py</code></td><td>Empty scaffold</td><td>Initial 0-byte root placeholder files</td></tr>
<tr><td><code>assets/banner.svg</code>, <code>assets/ucs-demo.svg</code></td><td>Documentation</td><td>Accessible SVG banner and animated UCS walkthrough (reduced-motion safe)</td></tr>
</tbody>
</table>
</details>
