export default function Footer() {
  return (
    <footer className="bg-white text-gray-600 px-8 py-14 border-t border-[#eef1f4]">
      <div className="grid md:grid-cols-4 gap-10 mb-10">
        <div>
          <img
            src="https://www.dhobig.com/assets/img/dg-logo-white.png"
            alt="Dhobi logo"
            className="h-12 w-auto mb-6"
          />
          <p className="text-sm text-gray-600 max-w-xs">
            Redefining the relationship between technology and personal style through artificial intelligence and sustainable care.
          </p>
          <div className="flex gap-3 mt-5">
              <a href="https://www.linkedin.com/company/dhobigonline/posts/?feedView=all" target="_blank" rel="noopener noreferrer" className="w-9 h-9 rounded-full border border-[#d7dee7] flex items-center justify-center text-gray-500 hover:text-[#037cb4]">in</a>
            <a href="#" className="w-9 h-9 rounded-full border border-[#d7dee7] flex items-center justify-center text-gray-500 hover:text-[#037cb4]">x</a>
            <a href="#" className="w-9 h-9 rounded-full border border-[#d7dee7] flex items-center justify-center text-gray-500 hover:text-[#037cb4]">yt</a>
          </div>
        </div>

        <div>
          <h3 className="text-xs font-semibold text-gray-900 tracking-[0.2em] mb-4">PLATFORM</h3>
          <ul className="space-y-3 text-sm">
            <li><a href="#" className="hover:text-[#037cb4]">AI Assistant</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Virtual Try-On</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Smart Wardrobe</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Integrations</a></li>
          </ul>
        </div>

        <div>
          <h3 className="text-xs font-semibold text-gray-900 tracking-[0.2em] mb-4">COMPANY</h3>
          <ul className="space-y-3 text-sm">
            <li><a href="#" className="hover:text-[#037cb4]">About Us</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Our Vision</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Sustainability</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Careers</a></li>
          </ul>
        </div>

        <div>
          <h3 className="text-xs font-semibold text-gray-900 tracking-[0.2em] mb-4">SUPPORT</h3>
          <ul className="space-y-3 text-sm">
            <li><a href="#" className="hover:text-[#037cb4]">Help Center</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Privacy Policy</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Terms of Service</a></li>
            <li><a href="#" className="hover:text-[#037cb4]">Cookie Policy</a></li>
          </ul>
        </div>
      </div>

      <div className="border-t border-[#eef1f4] pt-6 text-xs text-gray-500 flex flex-col md:flex-row items-center justify-between gap-3">
        <span>© 2026 DHOBIG AI ECOSYSTEM. ALL RIGHTS RESERVED.</span>
        <span>DESIGNED WITH ❤️ FOR YOUR LAUNDRY</span>
      </div>
    </footer>
  )
}
